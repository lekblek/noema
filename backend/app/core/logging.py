import json
import logging
import sys
from datetime import UTC, datetime
from traceback import extract_tb
from types import TracebackType
from typing import Literal

LOGGER = logging.getLogger("noema")


def traceback_locations(traceback: TracebackType | None) -> list[str]:
    return [f"{frame.filename}:{frame.lineno} in {frame.name}" for frame in extract_tb(traceback)]


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        data: dict[str, object] = {
            "timestamp": datetime.fromtimestamp(record.created, UTC).isoformat(),
            "severity": record.levelname,
            "message": record.getMessage(),
        }
        for field in ("request_id", "method", "path", "status_code", "duration_ms"):
            if hasattr(record, field):
                data[field] = getattr(record, field)
        if record.exc_info and (exception_type := record.exc_info[0]):
            data["exception_type"] = exception_type.__name__
            data["traceback"] = traceback_locations(record.exc_info[2])
        return json.dumps(data, ensure_ascii=False)


class PrettyFormatter(logging.Formatter):
    def formatException(self, ei: tuple[object, object, object]) -> str:
        traceback = ei[2]
        return (
            "\n".join(traceback_locations(traceback))
            if isinstance(traceback, TracebackType)
            else ""
        )


def configure_logging(level: str, log_format: Literal["json", "pretty"]) -> None:
    handler = logging.StreamHandler(sys.stdout)
    if log_format == "json":
        handler.setFormatter(JsonFormatter())
    else:
        handler.setFormatter(
            PrettyFormatter(
                "%(levelname)s %(message)s id=%(request_id)s %(method)s %(path)s "
                "%(status_code)s %(duration_ms)sms",
                defaults={
                    "request_id": "-",
                    "method": "-",
                    "path": "-",
                    "status_code": "-",
                    "duration_ms": "-",
                },
            )
        )
    LOGGER.handlers[:] = [handler]
    LOGGER.setLevel(level)
    LOGGER.propagate = False
