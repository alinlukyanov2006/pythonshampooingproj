from Filter.filter import Filter

class LowercaseFilter(Filter):
    def filtering(self, text: str) -> str:
        return text.lower()