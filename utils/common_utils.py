import inspect
import logging
from pathlib import Path

class CommonUtils:
    ROOT_DIR = Path(__file__).parent.parent

    @staticmethod
    def get_logger():
        loggerName = inspect.stack()[1][3]
        logger = logging.getLogger(loggerName)
        fileHandler = logging.FileHandler(CommonUtils.ROOT_DIR / 'log' / 'logfile.log')
        formatter = logging.Formatter("%(asctime)s :%(levelname)s : %(name)s : %(message)s")
        fileHandler.setFormatter(formatter)
        logger.setLevel(logging.INFO)
        logger.addHandler(fileHandler)
        return logger


    @staticmethod
    def extract_price(price_text: str) -> float:
        """Extract float value from price text like '$29.99' or 'Item total: $59.98'."""
        import re
        match = re.search(r"(\d+\.\d+)", price_text)
        return float(match.group(1)) if match else 0.0