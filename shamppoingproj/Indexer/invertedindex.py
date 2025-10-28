from collections import defaultdict
from typing import Dict, List
import os
from Run.file_run import FileRun
from logs.logger import Logger
from Indexer.base_index import BaseIndex
log = Logger.get(__name__)
class InvertedIndex(BaseIndex):
    def __init__(self):
        log.debug("InvertedIndex: initialize containers")
        self.index: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))

    def create_index(self, folder_path: str, stopwords_file: str = "stopwords.txt"):
        log.info("InvertedIndex: building from folder %s", folder_path)
        runner = FileRun()
        files_count = 0
        terms_added = 0
        for filename in os.listdir(folder_path):
            if not filename.endswith(".txt"):
                log.debug("InvertedIndex: skip non-txt %s", filename)
                continue
            full_path = os.path.join(folder_path, filename)
            tokens = runner.run(full_path, stopwords_file)
            files_count += 1
            for word in tokens:
                self.index[word][filename] += 1
                terms_added += 1

        log.info("InvertedIndex: done. files=%d, postings_added=%d, vocab=%d",
                 files_count, terms_added, len(self.index))

    def get_files_for_word(self, word: str) -> Dict[str, int]:
        return self.index.get(word, {})

    def vocabulary(self) -> List[str]:
        return sorted(self.index.keys())

    def documents(self) -> List[str]:
        docs = set()
        for postings in self.index.values():
            docs.update(postings.keys())
        return sorted(docs)
