from pathlib import Path

import appdirs

APP_NAME = "imagewriter"

CONFIG_FILE_DIRS = [Path(appdirs.user_config_dir(APP_NAME)), Path(f"/etc/{APP_NAME}")]

CONFIG_FILE_PATHS = [
    p for d in CONFIG_FILE_DIRS for p in [d / "config.yaml", d / "config.yml"]
]

DEFAULT_CONFIG_FILE_PATH = CONFIG_FILE_PATHS[0]
