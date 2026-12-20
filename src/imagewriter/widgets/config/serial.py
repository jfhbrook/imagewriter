from typing import Self

import ipywidgets as widgets  # type: ignore
from serial.tools.list_ports import comports

from imagewriter.client import Client


class PortWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        ports: list[str] = [port.device for port in comports()]

        super().__init__(
            options=ports, value=client.port, description="Serial Port:", disabled=False
        )

    @property
    def port(self: Self) -> str:
        assert isinstance(self.value, str)
        return self.value

    @port.setter
    def port(self: Self, port: str) -> None:
        self.value = port


class IncludeEighthDataBitWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Included" if settings.include_eighth_data_bit else "Ignored"

        super().__init__(
            options=["Ignored", "Included"],
            value=value,
            description="8th bit:",
        )

    @property
    def include_eighth_data_bit(self: Self) -> bool:
        return self.value == "Included"

    @include_eighth_data_bit.setter
    def include_eighth_data_bit(self: Self, include_eighth_data_bit: bool) -> None:
        self.value = "Included" if include_eighth_data_bit else "Ignored"
