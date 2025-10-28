from Filter.filter import Filter
from logs.logger import Logger
import os
from dotenv import load_dotenv
load_dotenv()
log = Logger.get(__name__)
class StopwordsFilter(Filter):
    def filtering(self, text: str, stopwords_file: str | None = None) -> str:
        path = stopwords_file or os.getenv("STOPWORDSTXT") or "stopwords.txt"
        try:
            log.debug("StopwordsFilter: loading stopwords from %s", path)
            with open(path, "r", encoding="utf-8") as f:
                stopwords = set(f.read().split())
        except Exception as e:
            log.error("StopwordsFilter: failed reading %s: %s", path, e, exc_info=True)
            stopwords = set()

        words = text.split()
        filtered = [w for w in words if w not in stopwords]
        return " ".join(filtered)
