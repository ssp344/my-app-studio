"""Repeat Review 4 HTML and retrieval checks in an isolated local app.

Run from the clone with .venv/bin/python -m scripts.evaluate_review4.
These are automated checks, never classmate observations.
"""

from datetime import datetime, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi.testclient import TestClient

from app.main import create_app
from app.settings import Settings


class PageLinks(HTMLParser):
    """Collect accessible link text without fetching external resources."""

    def __init__(self):
        super().__init__()
        self.links = {}
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.current = dict(attrs).get("href")
            self.links[self.current] = ""

    def handle_data(self, data):
        if self.current is not None:
            self.links[self.current] += data

    def handle_endtag(self, tag):
        if tag == "a":
            self.current = None


def main():
    """Save the actual repeated passages and answers after explicit assertions."""
    root = Path(__file__).resolve().parents[1]
    scratch = root / ".cache"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=scratch) as directory:
        settings = Settings(
            mode="development",
            origin="http://127.0.0.1:8014",
            database=Path(directory) / "evaluation.sqlite3",
            secret="review4-disposable-test-" + "x" * 48,
        )
        with TestClient(create_app(settings), base_url=settings.origin) as client:
            portfolio = client.get("/portfolio")
            assert portfolio.status_code == 200
            parser = PageLinks()
            parser.feed(portfolio.text)
            links = []
            for path, project in (
                ("/portfolio/rag", "PostgreSQL docs assistant"),
                ("/portfolio/delivery", "Physics Study-Guide Content System"),
            ):
                label = f"Read {project} case study →"
                assert parser.links[path] == label
                assert client.get(path).status_code == 200
                links.append({"path": path, "label": label, "status": 200})
            rag = client.get("/rag")
            assert rag.status_code == 200
            assert 'aria-describedby="search-help" disabled' in rag.text
            assert (
                "Before searching, click “Import selected excerpts” in the source "
                "panel to enable this button."
            ) in rag.text
            ids = ["psql", "copy", "json"]
            imported = client.post("/api/review/import", json={"source_ids": ids})
            assert imported.status_code == 200
            traces = []
            for question in (
                "Does jsonb support indexing?",
                "Does jsonb automatically encrypt credit card numbers?",
            ):
                response = client.post(
                    "/api/review/query",
                    json={"source_ids": ids, "question": question},
                )
                assert response.status_code == 200
                traces.append(response.json())
            assert traces[0]["status"] == "supported_excerpt"
            assert traces[0]["sources"][0]["url"] == (
                "https://www.postgresql.org/docs/18/datatype-json.html#DATATYPE-JSON"
            )
            assert "jsonb also supports indexing" in traces[0]["answer"]
            assert traces[1]["status"] == "insufficient_evidence"
            assert traces[1]["sources"] == []
            result = {
                "checked_at_utc": datetime.now(timezone.utc).isoformat(),
                "performed_by": "Codex automated local TestClient checks",
                "peer_retry": False,
                "environment": "isolated temporary development database",
                "portfolio_links": links,
                "rag_instruction_and_disabled_button": "passed HTML assertions",
                "import": imported.json(),
                "questions": traces,
                "limits": "No visual review, browser generation or peer retry.",
            }
    output = root / "docs/review-4/repeated-evaluation.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("Passed: link labels/destinations, import instruction, both exact questions.")
    print("Saved docs/review-4/repeated-evaluation.json; not a classmate retry.")


if __name__ == "__main__":
    main()
