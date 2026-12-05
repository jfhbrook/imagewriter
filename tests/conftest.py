import importlib.resources
from collections.abc import Callable, Generator
from typing import Any, Self, cast
from unittest.mock import Mock

import pytest
import structlog

from imagewriter.base.character import Language
from imagewriter.base.pitch import Pitch
from imagewriter.base.quality import Quality
from imagewriter.base.settings import Settings
from imagewriter.base.switch import (
    DIPSwitch,
    DIPSwitches,
    SoftwareSwitch,
    SoftwareSwitches,
)
from imagewriter.base.units import Inch
from imagewriter.config import Config
from imagewriter.connection import Connection
from imagewriter.container import Container
from imagewriter.encoding import (
    CR,
    LF,
    CharacterEncoder,
    Command,
    Print,
)
from imagewriter.serial import BaudRate, Serial, SerialProtocol
from imagewriter.test import TestPage as _TestPage

PANDOC_MARKDOWN: str = importlib.resources.read_text(
    __name__, "documents/test_pandoc.md"
)


@pytest.fixture(autouse=True, scope="session")
def disable_structlog():
    def drop(logger: Any, method_name: str, event_dict: Any) -> Any:
        raise structlog.DropEvent

    structlog.configure(processors=[drop], cache_logger_on_first_use=False)


@pytest.fixture
def encoded_text() -> Callable[[str | bytes], list[Command]]:
    def encoded_text(text: str | bytes) -> list[Command]:
        buffer: bytes = (
            text if isinstance(text, bytes) else text.encode(encoding="ascii")
        )
        return [Print(byte.to_bytes(byteorder="big")) for byte in buffer]

    return encoded_text


@pytest.fixture
def port() -> str:
    return "/dev/ttyUSB0"


@pytest.fixture
def config(port: str) -> Config:
    return Config(port=port)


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


@pytest.fixture
def container(config: Config) -> Generator[Container]:
    container = Container()

    with (
        container.config.override(config),
        container.serial.override(MockSerial(config.port)),
    ):
        yield container


@pytest.fixture
def dip_switches(container: Container) -> DIPSwitches:
    return container.dip_switches()


@pytest.fixture
def software_switches(container: Container) -> SoftwareSwitches:
    return container.software_switches()


@pytest.fixture
def anti_software_switches(software_switches: SoftwareSwitches) -> SoftwareSwitches:
    return SoftwareSwitches.replace(
        software_switches,
        language=Language.GERMAN,
        software_select_response_disabled=not software_switches.software_select_response_disabled,
        lf_when_line_full=not software_switches.lf_when_line_full,
        print_commands=not software_switches.print_commands,
        auto_lf_after_cr=not software_switches.auto_lf_after_cr,
        slashed_zero=not software_switches.slashed_zero,
        perforation_skip_disabled=not software_switches.perforation_skip_disabled,
        ignore_eighth_data_bit=not software_switches.ignore_eighth_data_bit,
    )


@pytest.fixture
def settings(
    container: Container, dip_switches: DIPSwitches, software_switches: SoftwareSwitches
) -> Generator[Settings]:
    # TODO: This is because I override default settings in the container - it's warty
    with container.settings.override(Settings(dip_switches, software_switches)):
        yield container.settings()


@pytest.fixture
def anti_settings(dip_switches: DIPSwitches, settings: Settings) -> Settings:

    return Settings(
        dip_switches=DIPSwitches(set(DIPSwitch) - dip_switches.switches),
        software_switches=SoftwareSwitches(
            set(SoftwareSwitch) - settings.software_switches.switches
        ),
        left_margin=2 * settings.left_margin,
        page_length=Inch(11 if dip_switches.form_length == 12 else 12),
        pitch=Pitch.ELITE_PROPORTIONAL,
        tab_stops=[Inch(0.5), Inch(1.0), Inch(1.5)],
        lines_per_inch=6 if settings.lines_per_inch == 8 else 8,
        cr_insertion=not settings.cr_insertion,
        paper_out_sensor=not settings.paper_out_sensor,
        quality=Quality.NEAR_LETTER_QUALITY,
        emoji_codes=not settings.emoji_codes,
    )


@pytest.fixture
def serial(container: Container) -> Serial:
    return container.serial()


@pytest.fixture
def connection(container: Container) -> Generator[Connection]:
    connection = container.connection()

    yield connection

    connection.shutdown()


@pytest.fixture
def character_encoder(settings: Settings) -> CharacterEncoder:
    return CharacterEncoder(settings)


@pytest.fixture
def hello_world(character_encoder: CharacterEncoder) -> list[Command]:
    return character_encoder.encode("Hello world!") + [CR, LF]


@pytest.fixture
def test_page(container: Container) -> _TestPage:
    return container.test_page()


@pytest.fixture
def pandoc_markdown() -> str:
    return PANDOC_MARKDOWN
