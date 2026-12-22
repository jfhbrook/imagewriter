import os
from collections.abc import Mapping
from pathlib import Path
from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.config.path import DEFAULT_CONFIG_FILE_PATH, eligible_config_paths


def _eligible_paths(env: Mapping[str, str] = os.environ) -> list[str]:
    return [
        str(p) for p in eligible_config_paths(env) if p.exists() or p.suffix == ".yaml"
    ]


def _selected_path(paths: list[str]) -> str:
    found: str | None = None
    for path in paths:
        if Path(path).exists():
            found = path
        continue

    if found is not None:
        return found

    return str(DEFAULT_CONFIG_FILE_PATH)


class ConfigPathWidget(widgets.Dropdown):
    def __init__(self: Self, env: Mapping[str, str] = os.environ) -> None:
        paths = _eligible_paths(env)
        super().__init__(
            options=paths,
            value=_selected_path(paths),
            description="Config File:",
            disabled=False,
            layout=widgets.Layout(width="600px"),
        )

    @property
    def path(self: Self) -> Path:
        return Path(self.value) if self.value else DEFAULT_CONFIG_FILE_PATH

    @path.setter
    def path(self: Self, path: Path) -> None:
        self.value = str(path)
