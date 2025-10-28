import os
from Indexer.invertedindex import InvertedIndex
from optimizer.tfidf import TFIDFCalculator
from Repo.index_repo import IndexMemoryRepo
from Search.search_engine import SearchEngine
from dotenv import load_dotenv
from logs.logger import Logger

log = Logger.get(__name__)

def main():
    load_dotenv()
    sample_texts = os.getenv("SAMPLE_TEXT")
    stopwordstxt = os.getenv("STOPWORDSTXT")
    log.info("MAIN: start. SAMPLE_TEXT=%s | STOPWORDS=%s", sample_texts, stopwordstxt)
    inv = InvertedIndex()
    inv.create_index(sample_texts, stopwords_file=stopwordstxt)
    tfidf_index = TFIDFCalculator(inv).compute_tfidf()
    repo = IndexMemoryRepo()
    repo.set_from_inverted(inv, tfidf_index)
    engine = SearchEngine(repo, stopwordstxt)
    query = "learning"
    results = engine.search(query=query, top_k=None, include_zero=True)
    log.info("MAIN: query='%s' -> %d results", query, len(results))
    results.sort(key=lambda x: x[1], reverse=True)
    for i, (doc, score) in enumerate(results, 1):
        print(f"{i}. {doc} — {score:.5f}")

if __name__ == "__main__":
    main()

