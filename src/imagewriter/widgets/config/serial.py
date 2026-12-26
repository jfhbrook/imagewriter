from typing import Self

import ipywidgets as widgets  # type: ignore
from serial.tools.list_ports import comports

from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label


class PortWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        ports: list[str] = [port.device for port in comports()]

        self._widget = widgets.Dropdown(
            options=ports,
            value=client.port,
            disabled=False,
            layout=widgets.Layout(width="200px"),
        )

        super().__init__([Label("Serial Port:"), self._widget])

    @property
    def port(self: Self) -> str:
        assert isinstance(self._widget.value, str)
        return self._widget.value

    @port.setter
    def port(self: Self, port: str) -> None:
        self._widget.value = port


class IncludeEighthDataBitWidget(widgets.HBox):
    INCLUDED = "Included"
    IGNORED = "Ignored"

    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        self._widget = widgets.Dropdown(options=[self.IGNORED, self.INCLUDED])

        super().__init__([Label("Include eighth data bit:"), self._widget])

        self.included = settings.include_eighth_data_bit

    @property
    def included(self: Self) -> bool:
        return self._widget.value == self.INCLUDED

    @included.setter
    def included(self: Self, value: bool) -> None:
        self._widget.value = self.INCLUDED if value else self.IGNORED
