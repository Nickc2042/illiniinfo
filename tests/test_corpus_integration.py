"""Exercise file loading, real rankers, and the Streamlit entry point together."""

import json
import os
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


APP = Path(__file__).resolve().parents[1] / "src" / "illiniinfo" / "app.py"
sys.path.insert(0, str(APP.parents[1]))

from illiniinfo.interface_backend import corpus_path, load_documents, load_search
from illiniinfo import retrieval


DOCUMENTS = [
    {
        "document_id": "test-cs225",
        "title": "CS course catalog",
        "heading": "CS 225",
        "text": "Data structures and algorithms.\nPrerequisites and course requirements.",
        "source_url": "https://catalog.illinois.edu/courses-of-instruction/cs/#cs225",
        "catalog_year": "2026-2027",
        "degree_program": "Computer Science BS",
        "collection_date": "2026-12-05",
    },
    {
        "document_id": "test-cs411",
        "title": "CS course catalog",
        "heading": "CS 411",
        "text": "Database systems and relational query processing.",
        "source_url": "https://catalog.illinois.edu/courses-of-instruction/cs/#cs411",
    },
]


class CorpusTests(unittest.TestCase):
    def tearDown(self):
        load_search.cache_clear()

    def test_json_and_jsonl_preserve_text_and_source_metadata(self):
        for text in (json.dumps(DOCUMENTS), "\ufeff" + "\n\n".join(map(json.dumps, DOCUMENTS))):
            with self.subTest(text=text):
                docs = load_documents(text.encode("utf-8"))
                self.assertEqual(docs[0], DOCUMENTS[0])
                self.assertEqual(docs[1]["catalog_year"], "Unknown")

    def test_invalid_corpora_are_rejected_before_indexing(self):
        cases = [
            (b"", "empty"),
            (b"[]", "empty"),
            (b"invalid json", "JSON"),
            (b"[false]", "record"),
            (b"[{}]", "document_id"),
            (json.dumps([dict(DOCUMENTS[0], text=" ")]).encode(), "text"),
            (json.dumps([dict(DOCUMENTS[0], source_url="https://illinois.edu.example.org")]).encode(), "source_url"),
            (json.dumps([DOCUMENTS[0], DOCUMENTS[0]]).encode(), "Duplicate document_id"),
            (json.dumps([dict(DOCUMENTS[0], catalog_year=2026)]).encode(), "catalog_year"),
        ]
        for data, message in cases:
            with self.subTest(message=message):
                with self.assertRaisesRegex(ValueError, message):
                    load_documents(data)
        with self.assertRaises(UnicodeError):
            load_documents(b"\xff")

    def test_paths_are_resolved_from_the_repository(self):
        root = APP.parents[2]
        with patch.dict(os.environ, {"ILLINIINFO_CORPUS_PATH": "data/collected.json"}):
            self.assertEqual(corpus_path(), root / "data/collected.json")
        with patch.dict(os.environ, {"ILLINIINFO_CORPUS_PATH": "/tmp/documents.jsonl"}):
            self.assertEqual(corpus_path(), Path("/tmp/documents.jsonl"))

    def test_cached_corpora_remain_independent_of_other_searches(self):
        data = json.dumps(DOCUMENTS).encode()
        first = load_search(data)
        self.assertIs(first, load_search(data))
        second = load_search(json.dumps([DOCUMENTS[1]]).encode())
        retrieval.buildIndexes([DOCUMENTS[1]])
        for method in ("tfidf", "bm25"):
            self.assertEqual(first("data structures", method=method)[0]["heading"], "CS 225")
            self.assertEqual(second("data structures", method=method), [])
            result = first("data structures", method=method)[0]
            self.assertEqual(result["degree_program"], DOCUMENTS[0]["degree_program"])
            self.assertEqual(result["collection_date"], DOCUMENTS[0]["collection_date"])

    def test_failed_legacy_rebuild_retains_the_working_index(self):
        retrieval.buildIndexes(DOCUMENTS)
        with self.assertRaises(ValueError):
            retrieval.buildIndexes([dict(DOCUMENTS[0], text="!!!")])
        self.assertEqual(retrieval.search("data structures")[0]["heading"], "CS 225")


class LiveInterfaceTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "documents.jsonl"
        self.enterContext(patch.dict(os.environ, {"ILLINIINFO_CORPUS_PATH": str(self.path)}))
        self.addCleanup(load_search.cache_clear)

    def write_documents(self, documents):
        self.path.write_text("\n".join(map(json.dumps, documents)), encoding="utf-8")

    def submit(self, app, question, method="TF-IDF"):
        app.text_input[0].input(question)
        app.radio[0].set_value(method)
        app.button[0].click().run()
        self.assertFalse(app.exception)

    def test_startup_builds_both_rankers_and_displays_real_results(self):
        self.write_documents(DOCUMENTS)
        app = AppTest.from_file(str(APP)).run()
        self.assertFalse(app.exception)
        self.assertFalse(app.button[0].disabled)
        for method in ("TF-IDF", "BM25"):
            self.submit(app, "data structures", method)
            self.assertEqual([node.value for node in app.subheader], ["1. CS 225"])
            self.assertEqual(app.get("link_button")[0].proto.url, DOCUMENTS[0]["source_url"])
            details = "\n".join(node.value for node in app.caption)
            self.assertIn("2026-2027", details)
            self.assertIn("test-cs225-p001", details)
            self.assertIn("Collected: 2026-12-05", details)
        self.submit(app, "relational query")
        self.assertTrue(any("Unknown" in node.value for node in app.caption))
        self.submit(app, "unfindablezzzz")
        self.assertTrue(app.info)
        self.assertFalse(app.get("link_button"))

    def test_missing_corpus_disables_search_then_recovers(self):
        app = AppTest.from_file(str(APP)).run()
        self.assertFalse(app.exception)
        self.assertTrue(app.button[0].disabled)
        self.assertTrue(any(str(self.path) in node.value for node in app.caption))
        self.write_documents(DOCUMENTS)
        app.run()
        self.submit(app, "data structures")
        self.assertEqual(app.subheader[0].value, "1. CS 225")

    def test_changed_or_invalid_corpus_clears_stale_results_and_recovers(self):
        self.write_documents(DOCUMENTS)
        app = AppTest.from_file(str(APP)).run()
        self.submit(app, "data structures")
        self.write_documents([DOCUMENTS[1]])
        app.run()
        self.assertFalse(app.get("link_button"))
        self.submit(app, "relational query", "BM25")
        self.assertEqual(app.subheader[0].value, "1. CS 411")
        for invalid in (
            "[]",
            "bad json",
            '[{"document_id": "missing-text"}]',
            json.dumps([dict(DOCUMENTS[0], text="!!!")]),
        ):
            with self.subTest(invalid=invalid):
                self.path.write_text(invalid, encoding="utf-8")
                app.run()
                self.assertFalse(app.exception)
                self.assertTrue(app.error)
                self.assertFalse(app.get("link_button"))
        self.write_documents(DOCUMENTS)
        app.run()
        self.submit(app, "data structures")
        self.assertEqual(app.subheader[0].value, "1. CS 225")


if __name__ == "__main__":
    unittest.main()
