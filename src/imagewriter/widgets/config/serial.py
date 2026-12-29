from typing import Any, Self

import ipywidgets as widgets  # type: ignore
from serial.tools.list_ports import comports

from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label


def _ports() -> list[str]:
    return [port.device for port in comports()]


class PortWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.port is not None

        self.widget = widgets.Dropdown(
            options=_ports(),
            value=client.config.port,
            disabled=False,
            layout=widgets.Layout(width="200px"),
        )

        self.widget.observe(self._on_select, names="value")

        super().__init__([Label("Serial Port:"), self.widget])

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        self.client.update_config(port=change["new"])

    @property
    def setting(self: Self) -> str:
        assert self.widget.value is not None
        return self.widget.value

    @setting.setter
    def setting(self: Self, port: str) -> None:
        self.widget.value = port


class IncludeEighthDataBitWidget(widgets.HBox):
    INCLUDED = "Included"
    IGNORED = "Ignored"

    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.include_eighth_data_bit is not None

        self.widget = widgets.Dropdown(
            value=self._selector(client.config.include_eighth_data_bit),
            options=[self.IGNORED, self.INCLUDED],
        )

        self.widget.observe(self._on_change, names="value")

        super().__init__([Label("Include eighth data bit:"), self.widget])

    def _selector(self: Self, value: bool) -> str:
        return self.INCLUDED if value else self.IGNORED

    def _value(self: Self, value: str) -> bool:
        return value == self.INCLUDED

    def _on_change(self: Self, change: dict[str, Any]) -> None:
        self.client.update_config(include_eighth_data_bit=self._value(change["new"]))

    @property
    def setting(self: Self) -> bool:
        assert self.widget.value is not None
        return self._value(self.widget.value)

    @setting.setter
    def setting(self: Self, value: bool) -> None:
        self.widget.value = self._selector(value)
