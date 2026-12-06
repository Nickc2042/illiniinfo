"""Adapt ranked results for the interface and supply its fixed preview."""

import json
import os
import re
from collections.abc import Iterable, Mapping
from functools import lru_cache
from importlib import import_module
from itertools import islice
from pathlib import Path
from urllib.parse import urlsplit


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def corpus_path():
    """Resolve relative corpus paths from the repository, independent of cwd."""
    path = Path(os.environ.get("ILLINIINFO_CORPUS_PATH", "data/documents.jsonl")).expanduser()
    return path if path.is_absolute() else PROJECT_ROOT / path


def load_documents(data: bytes) -> list[dict[str, str]]:
    """Read a JSON array or JSONL records in the retrieval document format."""
    text = data.decode("utf-8-sig").strip()
    if not text:
        raise ValueError("The corpus is empty. Add collected document records.")
    try:
        if text.startswith("["):
            rows = json.loads(text)
        else:
            rows = [json.loads(line) for line in text.splitlines() if line.strip()]
    except json.JSONDecodeError as exc:
        raise ValueError("The corpus must contain a JSON array or one JSON object per line.") from exc
    if not rows:
        raise ValueError("The corpus is empty. Add collected document records.")

    documents = []
    seen = set()
    for position, row in enumerate(rows, start=1):
        try:
            document = _normalize_record(row, "document_id")
        except ValueError as exc:
            raise ValueError(f"Document {position}: {exc}") from exc
        document_id = document["document_id"]
        if document_id in seen:
            raise ValueError(f"Duplicate document_id {document_id!r}. Give each section a unique ID.")
        seen.add(document_id)
        documents.append(document)
    return documents


@lru_cache(maxsize=2)
def load_search(data: bytes):
    """Reuse a corpus-owned index while its file contents stay the same."""
    module = import_module("illiniinfo.retrieval")
    return module.RetrievalIndex(load_documents(data)).search


def _official_source_url(value: str) -> bool:
    if "\\" in value or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in value):
        return False
    try:
        parts = urlsplit(value)
        hostname = parts.hostname or ""
        # Accessing port also validates an explicit port number.
        _ = parts.port
    except ValueError:
        return False
    return (
        parts.scheme in {"http", "https"}
        and parts.username is None
        and re.fullmatch(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)*illinois\.edu\.?", hostname)
        is not None
    )


def _normalize_record(row, identifier):
    if not isinstance(row, Mapping):
        raise ValueError("Expected a record with text and source metadata.")
    result = {}
    for field in (identifier, "title", "text", "source_url"):
        value = row.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"A nonempty {field} is required.")
        result[field] = value if field == "text" else value.strip()
    if not _official_source_url(result["source_url"]):
        raise ValueError("source_url must be an HTTP(S) URL on illinois.edu.")
    for field in ("heading", "catalog_year", "document_id", "degree_program", "collection_date"):
        value = row.get(field)
        if value is None:
            continue
        if not isinstance(value, str):
            raise ValueError(f"{field} must be a string.")
        if value.strip():
            result[field] = value.strip()
    result.setdefault("heading", "")
    if result.get("catalog_year", "unknown").casefold() == "unknown":
        result["catalog_year"] = "Unknown"
    return result


def normalize_results(rows: Iterable[Mapping], top_k: int) -> list[dict[str, str]]:
    """Keep the first top_k passage records in the retriever's order."""
    if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k < 1:
        raise ValueError("top_k must be a positive integer.")
    if isinstance(rows, (str, bytes, Mapping)) or not isinstance(rows, Iterable):
        raise ValueError("Search must return an iterable of passage records.")

    results = []
    for rank, row in enumerate(islice(rows, top_k), start=1):
        try:
            results.append(_normalize_record(row, "passage_id"))
        except ValueError as exc:
            raise ValueError(f"Result {rank}: {exc}") from exc
    return results


PREVIEW_QUERY = "Where can I look up CS 225 and the Computer Science BS technical core?"


def preview_results() -> list[dict[str, str]]:
    """Return two illustrative records based on Nick's source and section inventories."""
    return [
        {
            "passage_id": "preview-cs-225",
            "document_id": "UIUC-CS-002",
            "title": "CS - Computer Science",
            "heading": "CS 225",
            "text": "Open the CS course catalog and look for the CS 225 entry to read its course description.",
            "source_url": "https://catalog.illinois.edu/courses-of-instruction/cs/",
            "catalog_year": "2026–2027 (provisional)",
        },
        {
            "passage_id": "preview-cs-technical-core",
            "document_id": "UIUC-CSBS-001",
            "degree_program": "Grainger Computer Science BS",
            "title": "Computer Science, BS",
            "heading": "Computer Science Technical Core",
            "text": "Open the Computer Science, BS degree page and look for the Computer Science Technical Core section.",
            "source_url": "https://catalog.illinois.edu/undergraduate/engineering/computer-science-bs/",
            "catalog_year": "Unknown",
        },
    ]
