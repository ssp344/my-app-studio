"""Individual portfolio and a bounded, no-key document question-answering app."""

from collections import Counter, deque
import hashlib
import json
import math
from pathlib import Path
import re
import sqlite3
import time
from threading import Lock

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field

from app.features import review_graph

router = APIRouter()
CORPUS = Path(__file__).resolve().parents[2] / "corpus"
STOP = set(
    "a an the to of for is are does do can i my if on from in and or "
    "what how who it this that with as be by me into versus different "
    "between when has have your please tell about".split()
)
EXPANSIONS = {
    "laptop": "local client",
    "remote": "server",
    "import": "copy",
    "csv": "copy file",
    "reads": "read",
    "reading": "read",
    "stores": "store",
    "differs": "difference",
    "differ": "difference",
}
# A small, disclosed lexical vocabulary, not a semantic answerability model.
# Normalize both questions and evidence; never discard an unknown question term.
EVIDENCE_ALIASES = {
    "laptop": "client",
    "remote": "server",
    "machine": "server",
    "import": "copy",
    "csv": "file",
    "reads": "read",
    "reading": "read",
    "writes": "write",
    "writing": "write",
    "stores": "store",
    "stored": "store",
    "storing": "store",
    "differs": "difference",
    "differ": "difference",
    "support": "supports",
    "indexes": "indexing",
    "index": "indexing",
    "files": "file",
    "types": "type",
}


def evidence_terms(text):
    """Conservative content coverage; paraphrases outside this vocabulary refuse."""
    text = re.sub(r"\bwhite\s+space\b", "whitespace", text.lower())
    return {EVIDENCE_ALIASES.get(term, term) for term in tokens(text)}


def answer_evidence(question, passages):
    """Require question content in the actual quoted text, beyond a topic match.

    This blocks uncovered predicates (e.g. encryption) even when jsonb retrieves
    a high-scoring storage paragraph. Coverage is necessary, not entailment;
    quoted excerpts still require reader verification.
    """
    citations = []
    seen = set()
    for passage in passages:
        if passage["source_id"] not in seen:
            citations.append(passage)
            seen.add(passage["source_id"])
        if len(citations) == 2:
            break
    required = evidence_terms(question)
    covered = evidence_terms(" ".join(item["text"] for item in citations))
    # A paragraph's heading identifies its command even if the prose says
    # "this operation"; headings must not cover requested behavior/predicates.
    covered |= evidence_terms(" ".join(item["title"] for item in citations)) & {
        "copy",
        "\\copy",
        "psql",
        "json",
        "jsonb",
    }
    missing = sorted(required - covered)
    topic = required & {"copy", "\\copy", "json", "jsonb"}
    return (citations if topic and not missing else []), missing


def tokens(text, expand=False):
    """Retain the distinction between the literal commands COPY and backslash-copy."""
    terms = re.findall(r"\\copy|[a-z0-9]+", text.lower())
    result = [term for term in terms if term not in STOP]
    if expand:
        for term in terms:
            result.extend(EXPANSIONS.get(term, "").split())
    return result


def request_limiter():
    """Create a per-process rolling window shared by import and retrieval."""
    times = deque()
    lock = Lock()

    def admit():
        with lock:
            now = time.monotonic()
            while times and now - times[0] >= 60:
                times.popleft()
            if len(times) >= 120:
                raise HTTPException(429, "Please try again in one minute.")
            times.append(now)

    return admit


def connect(settings):
    """The corpus database is separate from existing account data."""
    path = settings.database.with_name("review-corpus.sqlite3")
    connection = sqlite3.connect(path, timeout=5)
    connection.execute(
        "CREATE TABLE IF NOT EXISTS chunks "
        "(id TEXT PRIMARY KEY, source_id TEXT NOT NULL, record TEXT NOT NULL)"
    )
    return connection


class ImportBody(BaseModel):
    """Only the three reviewed snapshots can be imported; no arbitrary URL fetching."""

    source_ids: list[str] = Field(min_length=1, max_length=3)


class QueryBody(ImportBody):
    """Bound query length and use each visitor's selected source set."""

    question: str = Field(min_length=3, max_length=500)


def validate_sources(source_ids):
    """Validate every source before any import side effects."""
    if not set(source_ids) <= {"psql", "copy", "json"}:
        raise HTTPException(422, "Choose only the permitted PostgreSQL snapshots.")


def retrieve(question, records, graph_ids=frozenset()):
    """Exact sparse TF-IDF cosine ranking; no remote service or learned embeddings."""
    documents = [tokens(record["title"] + " " + record["text"]) for record in records]
    frequencies = Counter(term for doc in documents for term in set(doc))
    idf = {
        term: math.log((1 + len(documents)) / (1 + count)) + 1
        for term, count in frequencies.items()
    }

    def vector(terms):
        counts = Counter(term for term in terms if term in idf)
        values = {
            term: (1 + math.log(count)) * idf[term] for term, count in counts.items()
        }
        norm = math.sqrt(sum(value * value for value in values.values())) or 1
        return {term: value / norm for term, value in values.items()}

    query_vector = vector(tokens(question, expand=True))
    ranked = []
    for record, terms in zip(records, documents):
        score = sum(
            value * query_vector.get(term, 0) for term, value in vector(terms).items()
        )
        if score >= 0.10 or record["id"] in graph_ids:
            ranked.append({**record, "score": round(score, 6)})
    return sorted(
        ranked,
        key=lambda item: (item["id"] not in graph_ids, -item["score"], item["id"]),
    )[:5]


@router.get("/portfolio", include_in_schema=False)
@router.get("/portfolio/{case}", include_in_schema=False)
def portfolio(request: Request, case: str = "index"):
    """Keep stable case-study URLs while leaving the bookstore homepage intact."""
    if case not in {"index", "career", "rag", "delivery"}:
        raise HTTPException(404)
    return request.app.state.templates.TemplateResponse(
        request=request, name="portfolio.html", context={"case": case}
    )


@router.get("/rag", include_in_schema=False)
def rag_page(request: Request):
    """A public reviewer demo without account creation."""
    return request.app.state.templates.TemplateResponse(
        request=request, name="rag.html", context={}
    )


@router.get("/api/review/sources")
def sources():
    """Publish the permitted import manifest, never host credentials."""
    return {
        "sources": json.loads((CORPUS / "sources.json").read_text()),
        "mode": "Oxigraph retrieval with optional browser FLAN-T5 generation",
        "license_url": "/api/review/license",
    }


@router.get("/api/review/license", response_class=PlainTextResponse)
def license_notice():
    """Retain the required notices alongside distributed excerpts."""
    return (CORPUS / "LICENSE-PostgreSQL.txt").read_text()


@router.post("/api/review/import")
def import_sources(body: ImportBody, request: Request):
    """Idempotently import approved snapshot excerpts with content-derived IDs."""
    request.app.state.admit_review_request()
    validate_sources(body.source_ids)
    selected = [
        record
        for record in json.loads((CORPUS / "chunks.json").read_text())
        if record["source_id"] in body.source_ids
    ]
    with connect(request.app.state.settings) as connection:
        before = connection.execute("SELECT count(*) FROM chunks").fetchone()[0]
        if request.app.state.settings.mode == "production":
            stored = {row[0] for row in connection.execute("SELECT id FROM chunks")}
            if any(item["id"] not in stored for item in selected):
                raise HTTPException(
                    409, "The operator must first import this snapshot."
                )
        else:
            connection.executemany(
                "INSERT OR IGNORE INTO chunks VALUES (?, ?, ?)",
                [
                    (item["id"], item["source_id"], json.dumps(item))
                    for item in selected
                ],
            )
        after = connection.execute("SELECT count(*) FROM chunks").fetchone()[0]
    return {
        "selected_chunks": len(selected),
        "inserted": after - before,
        "total_chunks": after,
        "chunk_ids": sorted(item["id"] for item in selected),
        "sample": selected[0],
        "license_url": "/api/review/license",
    }


@router.post("/api/review/query")
def query(body: QueryBody, request: Request):
    """Compose an extractive answer only from retrieved text, exposing its trace."""
    request.app.state.admit_review_request()
    validate_sources(body.source_ids)
    with connect(request.app.state.settings) as connection:
        records = [
            json.loads(row[0])
            for row in connection.execute("SELECT record FROM chunks")
        ]
    records = [item for item in records if item["source_id"] in body.source_ids]
    if not records:
        raise HTTPException(409, "Import the selected source snapshots first.")
    edges = review_graph.paths(tokens(body.question), {row["id"] for row in records})
    passages = retrieve(body.question, records, {e["chunk_id"] for e in edges})
    citations, missing = answer_evidence(body.question, passages)
    supported = bool(citations)
    answer = (
        "\n\n".join(
            f"[{index}] {item['text']}" for index, item in enumerate(citations, 1)
        )
        if supported
        else "Insufficient evidence in the selected imported excerpts. "
        "Try a question about PostgreSQL COPY, psql \\copy, or json/jsonb."
    )
    return {
        "question": body.question,
        "mode": "cited excerpts; optional browser FLAN-T5 generation",
        "status": "supported_excerpt" if supported else "insufficient_evidence",
        "answer": answer,
        "retrieved": passages,
        "graph_paths": edges,
        "evidence_check": {
            "method": "conservative lexical coverage of quoted text; not entailment",
            "uncovered_terms": missing,
        },
        "sources": [
            {
                "citation": index,
                "chunk_id": item["id"],
                "url": item["source_url"],
                "title": item["title"],
            }
            for index, item in enumerate(citations, 1)
        ],
        "corpus_digest": hashlib.sha256(
            "".join(sorted(item["id"] for item in records)).encode()
        ).hexdigest(),
    }
