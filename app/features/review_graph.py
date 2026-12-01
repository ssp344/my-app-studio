"""Query the PostgreSQL evidence graph in the embedded Oxigraph database."""

from functools import lru_cache
import os
from pathlib import Path

# Oxigraph exports these public types from its native extension.
from pyoxigraph import NamedNode, RdfFormat, Store  # pylint: disable=no-name-in-module

DATA = Path(__file__).resolve().parents[2] / "corpus" / "relationships.nq"
NS = "urn:pg18:"
SUBJECTS = {
    "psql_copy": {"psql", "\\copy", "laptop", "client"},
    "sql_copy": {"copy", "sql", "server"},
    "json": {"json"},
    "jsonb": {"jsonb"},
}
RELATIONS = {
    "file_reader": {"file", "csv", "reads", "read", "import", "laptop"},
    "storage_format": {"format", "storage", "store", "differ", "difference", "binary"},
    "supports": {"index", "indexes", "indexing"},
    "duplicate_keys": {"duplicate", "keys"},
}


@lru_cache(maxsize=1)
def graph():
    """Production opens a prebuilt read-only index; local runs load its RDF source."""
    index = os.getenv("REVIEW_GRAPH_INDEX")
    if index:
        return Store.read_only(index)
    store = Store()
    store.load(path=DATA, format=RdfFormat.N_QUADS)
    return store


def paths(terms, allowed):
    """Follow matching typed edges and resolve each named graph to an active chunk."""
    results = []
    for subject, aliases in SUBJECTS.items():
        if not aliases.intersection(terms):
            continue
        for relation, phrases in RELATIONS.items():
            if not phrases.intersection(terms):
                continue
            for edge in graph().quads_for_pattern(
                NamedNode(NS + subject), NamedNode(NS + relation), None, None
            ):
                chunk = edge.graph_name.value.removeprefix(NS)
                if chunk in allowed:
                    results.append(
                        {
                            "subject": subject,
                            "relation": relation,
                            "object": edge.object.value,
                            "chunk_id": chunk,
                        }
                    )
    return results
