from dataclasses import dataclass
from enum import Enum
from typing import Any, Self

from tabulate import tabulate

from imagewriter.base.character import Language
from imagewriter.base.motion import LinesPerInch
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.units import CharacterCount, Distance, Inch


def encode_tab_stops(pitch: Pitch, tab_stops: list[Distance | int]) -> list[Distance]:
    stops: list[Distance] = []

    for stop in tab_stops:
        if isinstance(stop, Distance):
            stops.append(stop)
        else:
            stops.append(CharacterCount(stop, pitch).into(Inch))

    return stops


def format_setting(settings: Any, name: str) -> str:
    if name == "tab_stops":
        return str(
            [str(stop) for stop in encode_tab_stops(settings.pitch, settings.tab_stops)]
        )

    setting = getattr(settings, name)

    if isinstance(setting, Enum):
        return str(setting.value)
    if isinstance(setting, bool):
        return "ON" if setting else "OFF"
    return str(setting)


def table(settings: Any) -> list[list[str]]:
    def _from_doc(name: str) -> tuple[str, str]:
        doc = getattr(settings, name).__doc__.strip()
        desc = doc.split("\n")[0]

        return (name, desc.removesuffix("."))

    fields = [
        ("left_margin", "The configured size of the left margin"),
        ("page_length", "The configured length of a page (11 or 12 inches)"),
        ("pitch", "The configured pitch"),
        ("tab_stops", "The configured tab stops"),
        ("distance_between_lines", "The distance between lines"),
        _from_doc("lines_per_inch"),
        (
            "cr_insertion",
            "Whether or not to insert carriage returns when encountering a line feed.",
        ),
        (
            "paper_out_sensor",
            "Whether or not the printer enters select mode when paper runs out",
        ),
        ("quality", "The configured print quality"),
        (
            "emoji_codes",
            "Whether or not character encoding respects Slack style emoji codes",
        ),
        _from_doc("language"),
        _from_doc("slashed_zero"),
        _from_doc("lf_when_line_full"),
        _from_doc("auto_lf_after_cr"),
        _from_doc("perforation_skip"),
        _from_doc("print_commands"),
        _from_doc("software_select_response"),
        _from_doc("include_eighth_data_bit"),
    ]

    return [
        [name, format_setting(settings, name), description]
        for name, description in fields
    ]


@dataclass
class Settings:
    left_margin: Distance
    page_length: Distance
    pitch: Pitch
    tab_stops: list[Distance]
    distance_between_lines: Distance
    lines_per_inch: LinesPerInch
    cr_insertion: bool
    paper_out_sensor: bool
    quality: Quality
    emoji_codes: bool
    language: Language
    slashed_zero: bool
    lf_when_line_full: bool
    auto_lf_after_cr: bool
    perforation_skip: bool
    print_commands: PrintCommands
    software_select_response: bool
    include_eighth_data_bit: bool

    @classmethod
    def string(cls: type[Self], settings: Any) -> str:
        return str(
            cls(
                left_margin=settings.left_margin,
                page_length=settings.page_length,
                pitch=settings.pitch,
                tab_stops=encode_tab_stops(settings.pitch, settings.tab_stops),
                distance_between_lines=settings.distance_between_lines,
                lines_per_inch=settings.lines_per_inch,
                cr_insertion=settings.cr_insertion,
                paper_out_sensor=settings.paper_out_sensor,
                quality=settings.quality,
                emoji_codes=settings.emoji_codes,
                language=settings.language,
                slashed_zero=settings.slashed_zero,
                lf_when_line_full=settings.lf_when_line_full,
                auto_lf_after_cr=settings.auto_lf_after_cr,
                perforation_skip=settings.perforation_skip,
                print_commands=settings.print_commands,
                software_select_response=settings.software_select_response,
                include_eighth_data_bit=settings.include_eighth_data_bit,
            )
        )

    @classmethod
    def table(cls: type[Self], settings: Any) -> str:
        return tabulate(table(settings), headers=["Name", "Value", "Description"])


SettingsFormatter = Settings

__all__ = ["SettingsFormatter"]
