"""Rank passages with corpus-owned indexes and the original module API."""

from illiniinfo.preprocessing import preProcessDoc
from illiniinfo.indexing import TF_IDF_Index, BM25_Index


class RetrievalIndex:
    """Keep one corpus and both rankers together across Streamlit reruns."""

    def __init__(self, docs):
        self.passages = []
        for doc in docs:
            self.passages.extend(preProcessDoc(doc))
        texts = [passage["text"] for passage in self.passages]
        self.tfidf = TF_IDF_Index(texts) if texts else None
        self.bm25 = BM25_Index(texts) if texts else None

    def search(self, query, *, method="tfidf", top_k=5):
        if method not in ("tfidf", "bm25"):
            raise ValueError("The METHOD has to be EITHER TF_IDF OR BM25")
        if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k < 1:
            raise ValueError("The top_k has to be a POSITIVE integer")
        if not isinstance(query, str) or not query.strip():
            return []
        if self.tfidf is None or self.bm25 is None:
            return []

        index = self.tfidf if method == "tfidf" else self.bm25
        ranked_passages = []
        for passage_index, score in index.search(query, top_k):
            passage = self.passages[passage_index].copy()
            passage["score"] = score
            ranked_passages.append(passage)
        return ranked_passages


# Preserve Kayetan's buildIndexes()/search() entry points for scripts and tests.
_default_index = RetrievalIndex([])
passages = _default_index.passages
TFIDFIndex = _default_index.tfidf
BM25Index = _default_index.bm25


def buildIndexes(docs):
    global _default_index, passages, TFIDFIndex, BM25Index
    # Publish the replacement only after both indexes have built successfully.
    index = RetrievalIndex(docs)
    passages = index.passages
    TFIDFIndex = index.tfidf
    BM25Index = index.bm25
    _default_index = index


def search(query, *, method="tfidf", top_k=5):
    return _default_index.search(query, method=method, top_k=top_k)
