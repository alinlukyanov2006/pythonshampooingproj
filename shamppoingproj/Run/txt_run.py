from Filter.lemmatization_filter import LemmatizationFilter
from Run.base_run import BaseRun
from Reader.text_reader import TextReader
from Filter.lowercase_filter import LowercaseFilter
from Filter.punctuation_filter import PunctuationFilter
from Filter.stopwords_filter import StopwordsFilter
from tokenizer import Tokenizer
from logs.logger import Logger

log = Logger.get(__name__)

class TextRun(BaseRun):
    def run(self, source: str, stopwords_file: str = "stopwords.txt") -> list[str]:

        log.debug("TextRun: raw query='%s'", source)

        text = TextReader().read(source)
        text = LowercaseFilter().filtering(text)
        text = PunctuationFilter().filtering(text)
        text = LemmatizationFilter().filtering(text)
        text = StopwordsFilter().filtering(text, stopwords_file)

        tokens = Tokenizer().tokenize(text)
        log.info("TextRun: processed query tokens=%s", tokens)
        return tokens
