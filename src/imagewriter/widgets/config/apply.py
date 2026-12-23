import os
from collections.abc import Mapping
from pathlib import Path
from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client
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
            layout=widgets.Layout(width="450px"),
        )

    @property
    def path(self: Self) -> Path:
        return Path(self.value) if self.value else DEFAULT_CONFIG_FILE_PATH

    @path.setter
    def path(self: Self, path: Path) -> None:
        self.value = str(path)


class ApplyButtonWidget(widgets.Button):
    def __init__(self: Self) -> None:
        super().__init__(
            description="Apply",
            tooltip="Apply settings",
        )


class SaveButtonWidget(widgets.Button):
    def __init__(self: Self) -> None:
        super().__init__(
            description="Apply",
            disabled=False,
            button_style="",
            tooltip="Apply settings",
        )


class ApplyStatusWidget(widgets.Label):
    NOT_APPLIED = "❓ Not yet applied"
    APPLIED = "✅ Applied successfully"
    SAVED = "✅ Applied successfully"
    ERROR = "❌ Error: {err}"

    def __init__(self: Self) -> None:
        super().__init__(value=self.NOT_APPLIED)

    def not_applied(self: Self) -> None:
        self.value = self.NOT_APPLIED

    def applied(self: Self) -> None:
        self.value = self.APPLIED

    def saved(self: Self) -> None:
        self.value = self.SAVED

    def error(self: Self, err: Exception) -> None:
        self.value = self.ERROR.format(err=err)


class ApplyWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        self._path_widget = ConfigPathWidget()
        self._load_button_widget = widgets.Button(
            description="Load",
            tooltip="Load configuration from a file",
            layout=widgets.Layout(width="150px"),
        )
        self._apply_button_widget = widgets.Button(
            description="Apply",
            tooltip="Apply configuration without saving",
            layout=widgets.Layout(width="150px"),
        )
        self._save_button_widget = widgets.Button(
            description="Save",
            tooltip="Save configuration to a file",
            layout=widgets.Layout(width="150px"),
        )

        self._apply_status_widget = ApplyStatusWidget()

        super().__init__(
            [
                widgets.VBox(
                    [
                        self._path_widget,
                        widgets.HBox(
                            [
                                self._load_button_widget,
                                self._apply_button_widget,
                                self._save_button_widget,
                            ]
                        ),
                    ]
                ),
                self._apply_status_widget,
            ]
        )
