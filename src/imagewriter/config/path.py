import os
from collections.abc import Mapping
from pathlib import Path

import appdirs

APP_NAME = "imagewriter"

CONFIG_FILE_DIRS = [Path(appdirs.user_config_dir(APP_NAME)), Path(f"/etc/{APP_NAME}")]

CONFIG_FILE_PATHS = [
    p for d in CONFIG_FILE_DIRS for p in [d / "config.yaml", d / "config.yml"]
]

DEFAULT_CONFIG_FILE_PATH = CONFIG_FILE_PATHS[0]


def env_config_paths(env: Mapping[str, str] = os.environ) -> list[Path]:
    """
    Paths defined by the environment.

    If the IMAGEWRITER_CONFIG env variable is set, it contains that path. Otherwise, it
    is an empty list.
    """

    return [Path(env["IMAGEWRITER_CONFIG"])] if "IMAGEWRITER_CONFIG" in env else []


def eligible_config_paths(env: Mapping[str, str] = os.environ) -> list[Path]:
    """
    List the following locations for config paths:

    - The path in the `IMAGEWRITER_CONFIG` environment variable, if defined
    - `~/.config/imagewriter/config.{yaml|yml}`
    - `/etc/imagewriter/config.{yaml|yml}`
    """

    return [*env_config_paths(env), *CONFIG_FILE_PATHS]
