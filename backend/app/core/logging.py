import json
import logging
import sys
from typing import Any

class JSONFormatter(logging.Formatter):
    """Custom formatter to format application logs into structured JSON strings."""
    def format(self, record: logging.LogRecord) -> str:
        log_record: dict[str, Any] = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
            "filename": record.filename,
            "line_number": record.lineno,
        }
        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_record)

def setup_logging() -> None:
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    
    # Direct all standard output streams to our custom JSON formatter
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JSONFormatter())
    logger.addHandler(handler)