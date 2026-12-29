from typing import Any

import imagewriter.widgets.config.serial
from imagewriter.client import Client
from imagewriter.widgets.config.serial import IncludeEighthDataBitWidget, PortWidget


def test_port(port: str, client: Client, monkeypatch) -> None:
    def _ports() -> list[Any]:
        return ["/dev/ttyUSB1", port]

    monkeypatch.setattr(imagewriter.widgets.config.serial, "_ports", _ports)

    widget = PortWidget(client)

    assert client.config.port == port
    assert widget.setting == port
    assert widget.widget.value == port

    widget.setting = "/dev/ttyUSB1"

    assert client.config.port == "/dev/ttyUSB1"
    assert widget.setting == "/dev/ttyUSB1"
    assert widget.widget.value == "/dev/ttyUSB1"


def test_include_eighth_data_bit(client: Client) -> None:
    widget = IncludeEighthDataBitWidget(client)

    assert client.config.include_eighth_data_bit
    assert widget.setting
    assert widget.widget.value == "Included"

    widget.setting = False

    assert not client.config.include_eighth_data_bit
    assert not widget.setting
    assert widget.widget.value == "Ignored"
