import importlib.resources
from collections.abc import Callable, Generator
from typing import Any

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
from imagewriter.client import Client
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
from imagewriter.serial import Serial
from imagewriter.test import TestPage as _TestPage
from tests.helpers import ConfigFixture, MockSerial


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


@pytest.fixture
def config_fixture() -> ConfigFixture:
    return ConfigFixture()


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
        left_margin=Inch(2),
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
    return _TestPage(container)


@pytest.fixture
def pandoc_markdown() -> str:
    return importlib.resources.read_text(__name__, "fixtures/test_pandoc.md")


@pytest.fixture
def client(container) -> Client:
    return Client(container)
