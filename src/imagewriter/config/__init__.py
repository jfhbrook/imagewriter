import os
from collections.abc import Mapping
from dataclasses import Field, asdict, dataclass, field, fields
from pathlib import Path
from typing import Any, Self

import yaml
from serial.tools.list_ports import comports
from typeguard import TypeCheckError, check_type

from imagewriter.base.character import Language
from imagewriter.base.motion import LinesPerInch
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.switch import (
    DIPSwitches,
)
from imagewriter.base.units import Distance
from imagewriter.config.error import ConfigValueError, ErrorInfo
from imagewriter.config.field_ import F
from imagewriter.config.log import log_extra_fields, log_file_not_found, logger
from imagewriter.config.map import (
    DIPSwitchMapper,
    DistanceBetweenLinesMapper,
    DistanceMapper,
    EnumMapper,
    LinesPerInchMapper,
    PrintCommandsMapper,
    QualityMapper,
    TabStopsMapper,
)
from imagewriter.config.path import CONFIG_FILE_PATHS, DEFAULT_CONFIG_FILE_PATH


def find_config_path(env: Mapping[str, str] = os.environ) -> Path:
    """
    Find a config file path with the following logic:

    - If the `IMAGEWRITER_CONFIG` environment variable is defined,
    use that path
    - Check for `~/.config/imagewriter/config.{yaml|yml}`
    - Check for `/etc/imagewriter/config.{yaml|yml}`
    - Return `~/.config/imagewriter/config.yaml`

    The returned path is not guaranteed to exist, as it may be used for saving a new
    config file.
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

    log_file_not_found()

    return DEFAULT_CONFIG_FILE_PATH


def default_port() -> str:
    """
    The default serial port.

    This typically corresponds to the most recently loaded serial device on the host.
    This is often correct when the serial device is a USB device plugged into a laptop,
    or if the device is the standard serial port on a PC.
    """

    return comports()[-1].device


@dataclass
class Config:
    """
    A configuration for the Imagewriter II.
    """

    port: str = field(default_factory=default_port)
    include_eighth_data_bit: bool | None = field(
        default=True, metadata={"setting": True}
    )

    dip_switches: DIPSwitches = field(
        default_factory=DIPSwitches.defaults, metadata={"mapper": DIPSwitchMapper()}
    )

    software_select_response: bool | None = field(
        default=None, metadata={"setting": True}
    )
    lf_when_line_full: bool | None = field(default=True, metadata={"setting": True})
    print_commands: PrintCommands | None = field(
        default=PrintCommands.CR_LF_AND_FF,
        metadata={"setting": True, "mapper": PrintCommandsMapper()},
    )
    auto_lf_after_cr: bool | None = field(default=False, metadata={"setting": True})
    slashed_zero: bool = field(default=False, metadata={"setting": True})
    perforation_skip: bool | None = field(default=True, metadata={"setting": True})

    left_margin: Distance | None = field(
        default=None, metadata={"setting": True, "mapper": DistanceMapper()}
    )
    page_length: Distance | None = field(
        default=None, metadata={"setting": True, "mapper": DistanceMapper()}
    )
    pitch: Pitch | None = field(
        default=None, metadata={"setting": True, "mapper": EnumMapper(Pitch)}
    )
    tab_stops: list[Distance] | None = field(
        default_factory=list, metadata={"setting": True, "mapper": TabStopsMapper()}
    )
    distance_between_lines: Distance | None = field(
        default=None, metadata={"setting": True, "mapper": DistanceBetweenLinesMapper()}
    )
    lines_per_inch: LinesPerInch | None = field(
        default=None, metadata={"mapper": LinesPerInchMapper()}
    )
    cr_insertion: bool | None = field(default=None, metadata={"setting": True})
    paper_out_sensor: bool | None = field(default=None, metadata={"setting": True})
    quality: Quality | None = field(
        default=Quality.NEAR_LETTER_QUALITY,
        metadata={"setting": True, "mapper": QualityMapper()},
    )
    emoji_codes: bool | None = field(default=True, metadata={"setting": True})
    language: Language | None = field(
        default=None, metadata={"setting": True, "mapper": EnumMapper(Language)}
    )

    @classmethod
    def load(cls: type[Self], path: Path) -> Self:
        """
        Load the config from a YAML file if present, otherwise return defaults.
        """

        # TODO: lines_per_inch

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

        cls._validate(config)

        kwargs = dict(config)

        for f in fields(cls):
            if F(f).is_mapped:
                value = config.get(f.name)

                kwargs[f.name] = F(f).mapper.from_(value)

        return cls(**kwargs)

    @classmethod
    def _validate(cls: type[Self], config: dict[str, Any]) -> None:
        extra = dict(config)

        cls._validate_exclusive(extra)

        errors: list[ErrorInfo] = []

        for f in fields(cls):
            cls._validate_field(extra, f, errors)

        log_extra_fields(extra)

        if not errors:
            return

        raise ConfigValueError(errors)

    @classmethod
    def _validate_exclusive(cls: type[Self], config: dict[str, Any]) -> None:
        for keys in [["distance_between_lines", "lines_per_inch"]]:
            count = 0
            for key in keys:
                if config.get(key) is not None:
                    count += 1

            if count > 1:
                raise ValueError(f"Can not set multiple of: {', '.join(keys)}")

    @classmethod
    def _validate_field(
        cls: type[Self],
        extra: dict[str, Any],
        field: Field,
        errors: list[tuple[str, Exception]],
    ) -> None:
        if field.name in extra:
            try:
                f = F(field)
                value = extra.pop(field.name)

                if f.is_mapped:
                    f.mapper.validate(value)
                else:
                    cls._validate_type(value, field)

            except ValueError as exc:
                errors.append((field.name, exc))

    @classmethod
    def _validate_type(cls: type[Self], value: Any, field: Field) -> None:
        try:
            check_type(value, field.type)
        except TypeCheckError as exc:
            raise ValueError(str(exc))

    @property
    def _yaml(self: Self) -> dict[str, Any]:
        config = asdict(self)

        mappers = {
            field.name: F(field).mapper for field in fields(self) if F(field).is_mapped
        }

        for key in dict(config):
            if config[key] is None:
                config.pop(key)
            elif key in mappers:
                value = config.pop(key)
                config[key] = mappers[key].to(value)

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
            if F(field).is_setting and getattr(self, field.name) is not None
        }
