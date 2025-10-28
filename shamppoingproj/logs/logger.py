# logger.py
import logging
import os

class Logger:
    @staticmethod
    def get(name: str) -> logging.Logger:
        logger = logging.getLogger(name)
        if logger.handlers:
            return logger

        os.makedirs("", exist_ok=True)

        logger.setLevel(logging.DEBUG)

        # כותב רק לקובץ, לא למסך
        file_handler = logging.FileHandler("app.log", encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)

        fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
        file_handler.setFormatter(fmt)

        logger.addHandler(file_handler)
        logger.propagate = False
        return logger
