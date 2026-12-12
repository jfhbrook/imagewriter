import os
from dataclasses import Field, asdict, dataclass, field, fields
from pathlib import Path
from typing import Any, Self

import appdirs
import structlog
import yaml
from serial.tools.list_ports import comports

from imagewriter.base.character import Language
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.switch import DIPSwitches
from imagewriter.base.units import Distance

logger = structlog.get_logger()

APP_NAME = "imagewriter"


def setting(**kwargs: Any) -> Any:
    """
    A setting field.
    """

    return field(**kwargs, metadata={"is_setting": True})


def is_setting(field: Field) -> bool:
    """
    Whether or not a field is a settings.
    """

    return field.metadata.get("is_setting", False)


CONFIG_FILE_DIRS = [Path(appdirs.user_config_dir(APP_NAME)), Path(f"/etc/{APP_NAME}")]

CONFIG_FILE_PATHS = [
    p for d in CONFIG_FILE_DIRS for p in [d / "config.yaml", d / "config.yml"]
]


class ConfigPathError(FileNotFoundError):
    """
    A configuration file was not found.
    """

    def __init__(self: Self) -> None:
        print(CONFIG_FILE_DIRS)
        paths = [str(p) for p in CONFIG_FILE_DIRS]
        print(paths)
        message = f"config.yaml not found in: {', '.join(paths)}"

        super().__init__(message)


def yaml_config() -> dict[str, Any]:
    """
    Get the configuration file as raw loaded YAML.
    """

    for path in CONFIG_FILE_PATHS:
        try:
            with open(str(path), "r") as f:
                return yaml.load(f, Loader=yaml.Loader)
        except FileNotFoundError:
            continue

    raise ConfigPathError()


def default_port() -> str:
    """
    The default serial port.
    """
    return comports()[-1].device


@dataclass
class Config:
    """
    A configuration for the Imagewriter II.
    """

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

    @classmethod
    def load(cls: type[Self]) -> Self:
        try:
            config = yaml_config()
            return cls._from_yaml(config)
        except ConfigPathError as exc:
            logger.warning(exc, paths=CONFIG_FILE_PATHS)
        return cls()

    @classmethod
    def _from_yaml(cls: type[Self], config: dict[str, Any]) -> Self:
        return cls(**config)

    def settings_dict(self: Self) -> dict[str, Any]:
        """
        Get settings as a dictionary
        """

        return {
            field.name: getattr(self, field.name)
            for field in fields(self)
            if is_setting(field) and getattr(self, field.name) is not None
        }

    def write(self: Self, path: Path = CONFIG_FILE_PATHS[0]) -> None:
        """
        Write the config file.
        """
        os.makedirs(str(path.parent), exist_ok=True)

        with open(str(path), "w") as f:
            f.write(yaml.dump(asdict(self), Dumper=yaml.Dumper))
