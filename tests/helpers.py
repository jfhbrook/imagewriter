import importlib.resources
import tempfile
from pathlib import Path
from typing import Any, Self, cast
from unittest.mock import Mock

from imagewriter.config import Config
from imagewriter.serial import BaudRate, Serial, SerialProtocol


class TestConfig(Config):
    @property
    def as_written(self: Self) -> str:
        with tempfile.NamedTemporaryFile() as tmp:
            path = Path(tmp.name)
            self.write(path)

            with open(str(path), "r", encoding="utf-8") as f:
                return f.read()


class ConfigFixture:
    def _get(self: Self, name: str) -> TestConfig:
        with importlib.resources.path(__name__, f"fixtures/{name}.config.yaml") as path:
            return TestConfig.load(path)

    def well_formed(self: Self) -> TestConfig:
        return self._get("well_formed")

    def complete(self: Self) -> TestConfig:
        return self._get("complete")

    def incorrect_types(self: Self) -> TestConfig:
        return self._get("incorrect_types")

    def no_dip_switches(self: Self) -> TestConfig:
        return self._get("no_dip_switches")

    def exclusive(self: Self) -> TestConfig:
        return self._get("exclusive")

    def distance_between_lines(self: Self) -> TestConfig:
        return self._get("distance_between_lines")


class MockSerial(Serial):
    def __init__(
        self: Self,
        port: str | None = None,
        baudrate: BaudRate = 9600,
        timeout: float | None = None,
        protocol: SerialProtocol = SerialProtocol.HARDWARE_HANDSHAKE,
        write_timeout: float | None = None,
        inter_byte_timeout: float | None = None,
        exclusive: bool | None = None,
    ) -> None:
        super().__init__(
            port,
            baudrate,
            timeout,
            protocol,
            write_timeout,
            inter_byte_timeout,
            exclusive,
        )

        # Overrides for cts, rtscts, etc
        self._cts: bool = True
        self._rtscts: bool = protocol == SerialProtocol.HARDWARE_HANDSHAKE
        self._xonxoff: bool = protocol == SerialProtocol.XONXOFF

        # Mocked methods
        cast(Any, self).write = Mock(name="Serial().write", return_value=1)
        cast(Any, self).flush = Mock(name="Serial().flush", return_value=1)

    @property
    def cts(self: Self) -> bool:
        return self._cts

    @cts.setter
    def cts(self: Self, cts: bool) -> None:
        self._cts = cts

    @property
    def rtscts(self: Self) -> bool:
        return self._rtscts

    @rtscts.setter
    def rtscts(self: Self, rtscts: bool) -> None:
        self._rtscts = rtscts

    @property
    def xonxoff(self: Self) -> bool:
        return self._xonxoff

    @xonxoff.setter
    def xonxoff(self: Self, xonxoff: bool) -> None:
        self._xonxoff = xonxoff

    def open(self: Self) -> None:
        pass

    def close(self: Self) -> None:
        pass
