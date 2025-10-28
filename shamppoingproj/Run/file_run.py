from Filter.lemmatization_filter import LemmatizationFilter
from Run.base_run import BaseRun
from Reader.file_reader import FileReader
from Filter.lowercase_filter import LowercaseFilter
from Filter.punctuation_filter import PunctuationFilter
from Filter.stopwords_filter import StopwordsFilter
from tokenizer import Tokenizer
from logs.logger import Logger

log = Logger.get(__name__)

class FileRun(BaseRun):
    def run(self, source: str, stopwords_file: str = "stopwords.txt") -> list[str]:

        log.info("FileRun: start processing file %s", source)

        try:
            text = FileReader().read(source)

            log.debug("FileRun: raw text length=%d", len(text))

            text = LowercaseFilter().filtering(text)
            text = PunctuationFilter().filtering(text)
            text = LemmatizationFilter().filtering(text)
            text = StopwordsFilter().filtering(text, stopwords_file)

            tokens = Tokenizer().tokenize(text)

            log.debug("FileRun: tokens after filtering=%d", len(tokens))


            log.info("FileRun: finished %s", source)
            return tokens

        except Exception as e:

            log.error("FileRun: error processing %s: %s", source, e, exc_info=True)
            return []
