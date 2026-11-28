from dataclasses import dataclass
from pprint import pformat
from typing import Any

from imagewriter.base.character import Language
from imagewriter.base.motion import LinesPerInch
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.units import Distance, Inch, Length


def _encode_tab_stops(pitch: Pitch, tab_stops: list[Length]) -> list[Distance]:
    stops: list[Distance] = []

    for stop in tab_stops:
        if isinstance(stop, Distance):
            stops.append(stop)
        else:
            stops.append(Inch(stop / pitch.characters_per_inch))

    return stops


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


def format_settings(settings: Any) -> str:
    return pformat(
        Settings(
            left_margin=settings.left_margin,
            page_length=settings.page_length,
            pitch=settings.pitch,
            tab_stops=_encode_tab_stops(settings.pitch, settings.tab_stops),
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
