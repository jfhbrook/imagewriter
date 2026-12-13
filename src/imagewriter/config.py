import os
from collections.abc import Mapping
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
from imagewriter.base.switch import (
    DIPSwitch,
    DIPSwitches,
)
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

DEFAULT_CONFIG_FILE_PATH = CONFIG_FILE_PATHS[0]


def _log_not_found() -> None:
    paths = [str(p) for p in CONFIG_FILE_DIRS]
    message = f"config.yaml not found in: {', '.join(paths)}"

    logger.debug(message, paths=CONFIG_FILE_PATHS)


def find_config_path(env: Mapping[str, str] = os.environ) -> Path:
    """
    Find a config file path.
    """

    paths = (
        [Path(env["IMAGEWRITER_CONFIG"])]
        if "IMAGEWRITER_CONFIG" in env
        else CONFIG_FILE_PATHS
    )

    for path in paths:
        try:
            with open(str(path), "r"):
                return path
        except FileNotFoundError:
            continue

    _log_not_found()

    return DEFAULT_CONFIG_FILE_PATH


def default_port() -> str:
    """
    The default serial port.
    """
    return comports()[-1].device


class DIPSwitchMapper:
    @classmethod
    def from_(cls: type[Self], dip_switches: list[str] | None) -> DIPSwitches:
        if dip_switches is None:
            return DIPSwitches.defaults()

        return DIPSwitches({DIPSwitch(key) for key in dip_switches})

    @classmethod
    def to(cls: type[Self], dip_switches: DIPSwitches) -> list[str]:
        return [switch.value for switch in dip_switches.switches]


@dataclass
class Config:
    """
    A configuration for the Imagewriter II.
    """

    port: str = field(default_factory=default_port)
    dip_switches: DIPSwitches = field(default_factory=DIPSwitches.defaults)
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
    def load(cls: type[Self], path: Path) -> Self:
        """
        Load the config from a YAML file if present, otherwise return defaults.
        """

        try:
            with open(str(path), "r") as f:
                config = yaml.load(f, Loader=yaml.Loader)
            return cls._from_yaml(config)
        except FileNotFoundError as exc:
            logger.debug(exc, path=path)
        return cls()

    @classmethod
    def _from_yaml(cls: type[Self], config: dict[str, Any] | None) -> Self:
        config = config if config is not None else {}

        kwargs = dict(config)
        dip_switches = config.get("dip_switches")

        kwargs["dip_switches"] = DIPSwitchMapper.from_(dip_switches)

        return cls(**kwargs)

    @property
    def _yaml(self: Self) -> dict[str, Any]:
        config = asdict(self)

        for key in dict(config):
            if config[key] is None:
                config.pop(key)

        dip_switches = config.pop("dip_switches")

        config["dip_switches"] = DIPSwitchMapper.to(dip_switches)

        return config

    def write(self: Self, path: Path = DEFAULT_CONFIG_FILE_PATH) -> None:
        """
        Write the config file.
        """

        os.makedirs(str(path.parent), exist_ok=True)

        write_path = path.parent / ".config.yaml"

        with open(str(write_path), "w") as f:
            f.write(yaml.dump(self._yaml, Dumper=yaml.Dumper))

        write_path.replace(path)

    @property
    def settings(self: Self) -> dict[str, Any]:
        """
        Settings as a dictionary.
        """

        return {
            field.name: getattr(self, field.name)
            for field in fields(self)
            if is_setting(field) and getattr(self, field.name) is not None
        }
