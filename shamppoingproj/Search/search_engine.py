from typing import Dict, List, Tuple, Optional
from Filter.lowercase_filter import LowercaseFilter
from Filter.punctuation_filter import PunctuationFilter
from Filter.stopwords_filter import StopwordsFilter
from Run.txt_run import TextRun
from tokenizer import Tokenizer
from logs.logger import Logger
from Search.base_search import BaseSearch
log = Logger.get(__name__)
class SearchEngine(BaseSearch):
    def __init__(self, repo, stopwords_file: str = "stopwords.txt"):
        self.repo = repo
        self.lower = LowercaseFilter()
        self.punct = PunctuationFilter()
        self.stop = StopwordsFilter()
        self.stopwords_file = stopwords_file
        self.tok = Tokenizer()

    def process_query(self, q: str) -> List[str]:
        log.debug("Search: raw query='%s'", q)
        runner = TextRun()
        tokens = runner.run(q, self.stopwords_file)
        log.info("Search: processed tokens=%s", tokens)
        return tokens

    def search(self, query: str, top_k: Optional[int] = None, include_zero: bool = False) -> List[Tuple[str, float]]:
        tokens = self.process_query(query)

        scores: Dict[str, float] = {}
        for w in tokens:
            for doc, s in self.repo.tfidf_for_word(w).items():
                scores[doc] = scores.get(doc, 0.0) + s

        if include_zero:
            for doc in self.repo.documents():
                scores.setdefault(doc, 0.0)

        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

        log.info("Search: results=%d, best_score=%.6f", len(ranked), ranked[0][1] if ranked else 0.0)

        if top_k is not None:
            ranked = ranked[:top_k]
        return ranked
