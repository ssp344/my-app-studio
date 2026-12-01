"""Operator-only publication of the bundled, versioned PostgreSQL excerpts."""

import json

from app.features.review import CORPUS, connect
from app.settings import Settings


def publish(settings):
    """Publish missing bundled records in one transaction and keep stable IDs."""
    rows = json.loads((CORPUS / "chunks.json").read_text())
    with connect(settings) as database:
        database.executemany(
            "INSERT OR IGNORE INTO chunks VALUES (?, ?, ?)",
            [(row["id"], row["source_id"], json.dumps(row)) for row in rows],
        )
        return database.total_changes


if __name__ == "__main__":
    print(f"New chunks: {publish(Settings.load())}")
