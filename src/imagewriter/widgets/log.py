from collections.abc import MutableMapping
from io import TextIOBase
from typing import Any, Self, TextIO, cast

import structlog
from IPython import get_ipython


class LogConsoleWriter(TextIOBase):
    """
    Write logs to the Jupyter debug console instead of stdout
    """

    def writable(self: Self) -> bool:
        return True

    def readable(self: Self) -> bool:
        return False

    def write(self: Self, message: str) -> int:
        if not message:
            return 0

        kernel = get_ipython().kernel

        kernel.session.send(
            kernel.iopub_socket,
            "stream",
            {"name": "stdout", "text": message},
            parent={},
        )

        return len(message)

    def read(self: Self, size: int | None = -1) -> str:
        raise NotImplementedError("LogConsoleWriter.read")

    def flush(self) -> None:
        pass


RETAINED_FIELDS = {"event", "level", "timestamp"}


def strip_fields(
    logger: str, method_name: str, event_dict: MutableMapping[str, Any]
) -> dict[str, Any]:
    """
    Strip metadata fields to improve Jupyerlab performance
    """

    return {k: v for k, v in event_dict.items() if k in RETAINED_FIELDS}


def configure_logging() -> None:
    writer: TextIO = cast(TextIO, LogConsoleWriter())

    structlog.reset_defaults()

    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.add_log_level,
            strip_fields,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.dev.ConsoleRenderer(colors=False, pad_event_to=20),
        ],
        logger_factory=structlog.PrintLoggerFactory(file=writer),
        cache_logger_on_first_use=False,
    )
