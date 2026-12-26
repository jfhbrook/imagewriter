from typing import Any

import structlog

from imagewriter.config.path import CONFIG_FILE_DIRS, CONFIG_FILE_PATHS

logger = structlog.get_logger()


def log_file_not_found() -> None:
    paths = [str(p) for p in CONFIG_FILE_DIRS]
    message = f"Config file not found in: {', '.join(paths)}"

    logger.debug(message, paths=CONFIG_FILE_PATHS)


def log_extra_fields(extra: dict[str, Any]) -> None:
    for key in extra:
        logger.warning(f"Extra config field: {key}")
