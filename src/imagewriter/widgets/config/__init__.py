from typing import Protocol, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.settings import Settings
from imagewriter.client import Client
from imagewriter.connection import Connection
from imagewriter.encoding.settings import apply_settings
from imagewriter.widgets.config.advanced import AdvancedConfigWidget
from imagewriter.widgets.config.common import CommonConfigWidget
from imagewriter.widgets.config.path import ConfigPathWidget


class ApplyButtonWidget(widgets.Button):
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
    ERROR = "❌ Error: {err}"

    def __init__(self: Self) -> None:
        super().__init__(value=self.NOT_APPLIED)

    def not_applied(self: Self) -> None:
        self.value = self.NOT_APPLIED

    def applied(self: Self) -> None:
        self.value = self.APPLIED

    def error(self: Self, err: Exception) -> None:
        self.value = self.ERROR.format(err=err)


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

        self._apply_button = ApplyButtonWidget()
        self._apply_status = ApplyStatusWidget()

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
                self._path_widget,
                widgets.HBox(
                    [
                        self._apply_button,
                        self._apply_status,
                    ]
                ),
            ]
        )

    @property
    def settings(self: Self) -> Settings:
        raise NotImplementedError("settings")

    @settings.setter
    def settings(self: Self, settings: Settings) -> None:
        raise NotImplementedError("settings")

    def apply(self: Self, connection: Connection) -> None:
        commands = apply_settings(self.settings)
        try:
            connection.write(commands)
            self.applied()
        except Exception as exc:
            self.error(exc)
            raise

        self.applied()

    def not_applied(self: Self) -> None:
        self._apply_status.not_applied()

    def applied(self: Self) -> None:
        self._apply_status.applied()

    def error(self: Self, err: Exception) -> None:
        self._apply_status.error(err)

    def on_apply(self: Self, callback: ConfigCallback) -> None:
        def cb(button: widgets.Button) -> None:
            callback(self)

        self._apply_button.on_click(cb)
