from typing import Protocol, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.settings import Settings
from imagewriter.client import Client
from imagewriter.widgets.config.advanced import AdvancedConfigWidget
from imagewriter.widgets.config.apply import ApplyWidget
from imagewriter.widgets.config.common import CommonConfigWidget
from imagewriter.widgets.config.path import ConfigPathWidget


class ConfigCallback(Protocol):
    def __call__(self: Self, widget: ConfigWidget) -> None: ...


class ConfigWidget(widgets.VBox):
    def __init__(self: Self, client: Client) -> None:
        # Current settings may include things not in the config
        self._settings = client.settings

        self._path_widget = ConfigPathWidget()

        # TODO: DIP switches

        self._common_config_widget = CommonConfigWidget(client)
        self._advanced_config_widget = AdvancedConfigWidget(client)

        self._apply_widget = ApplyWidget(client)

        super().__init__(
            [
                widgets.Accordion(
                    titles=("Common Settings", "Advanced Settings"),
                    selected_index=0,
                    children=[
                        self._common_config_widget,
                        self._advanced_config_widget,
                    ],
                ),
                self._apply_widget,
            ]
        )

    @property
    def settings(self: Self) -> Settings:
        raise NotImplementedError("settings")

    @settings.setter
    def settings(self: Self, settings: Settings) -> None:
        raise NotImplementedError("settings")
