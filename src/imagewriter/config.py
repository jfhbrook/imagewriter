from dataclasses import Field, dataclass, field, fields
from pathlib import Path
from typing import Any, Self

import appdirs
import yaml
from serial.tools.list_ports import comports

from imagewriter.base.character import Language
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.switch import DIPSwitches
from imagewriter.base.units import Distance

APP_NAME = "imagewriter"


def setting(**kwargs: Any) -> Any:
    return field(**kwargs, metadata={"is_setting": True})


def is_setting(field: Field) -> bool:
    return field.metadata.get("is_setting", False)


CONFIG_FILE_DIRS = [Path(p) for p in appdirs.user_config_dir(APP_NAME)] + [
    Path(f"/etc/{APP_NAME}")
]


CONFIG_FILE_PATHS = [
    p for d in CONFIG_FILE_DIRS for p in [d / "config.yaml", d / "config.yml"]
]


class ConfigPathError(FileNotFoundError):
    def __init__(self: Self) -> None:
        paths = [str(p) for p in CONFIG_FILE_DIRS]
        super().__init__(f"config.yaml not found in: {', '.join(paths)}")


def config_data() -> dict[str, Any]:
    for path in CONFIG_FILE_PATHS:
        try:
            with open(str(path), "r") as f:
                return yaml.load(f, Loader=yaml.Loader)
        except FileNotFoundError:
            continue

    raise ConfigPathError()


def default_port() -> str:
    return comports()[-1].device


@dataclass
class Config:
    port: str = field(default_factory=default_port)
    dip_switches: DIPSwitches | None = None

    left_margin: Distance | None = setting(default=None)
    page_length: Distance | None = setting(default=None)
    pitch: Pitch | None = setting(default=None)
    tab_stops: list[Distance] | None = setting(default=None)
    distance_between_lines: Distance | None = setting(default=None)
    # lines_per_inch: LinesPerInch | None,
    cr_insertion: bool | None = setting(default=None)
    paper_out_sensor: bool | None = setting(default=None)
    quality: Quality | None = setting(default=None)
    emoji_codes: bool | None = setting(default=None)
    language: Language | None = setting(default=None)
    slashed_zero: bool | None = setting(default=None)
    lf_when_line_full: bool | None = setting(default=True)
    auto_lf_after_cr: bool | None = setting(default=None)
    perforation_skip: bool | None = setting(default=True)
    print_commands: PrintCommands | None = setting(default=None)
    software_select_response: bool | None = setting(default=None)
    include_eighth_data_bit: bool | None = setting(default=True)

    def settings_dict(self: Self) -> dict[str, Any]:
        return {
            field.name: getattr(self, field.name)
            for field in fields(self)
            if is_setting(field) and getattr(self, field.name) is not None
        }
