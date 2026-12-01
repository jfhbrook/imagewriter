from dataclasses import dataclass
from enum import Enum
from typing import Any, Protocol, Self

from imagewriter.base.character import Language
from imagewriter.base.motion import LinesPerInch
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.units import Distance, Inch, Length

DIP_SWITCH_KEYS = [
    "1-1",
    "1-2",
    "1-3",
    "1-4",
    "1-5",
    "1-6",
    "1-7",
    "1-8",
    "2-1",
    "2-2",
    "2-3",
    "2-4",
]


class DIPSwitchesProtocol(Protocol):
    @property
    def switches(self: Self) -> set[Any]: ...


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


class SettingsProtocol(Protocol):
    @property
    def left_margin(self: Self) -> Distance: ...

    @property
    def page_length(self: Self) -> Distance: ...

    @property
    def pitch(self: Self) -> Pitch: ...

    @property
    def tab_stops(self: Self) -> list[Length]: ...

    @property
    def distance_between_lines(self: Self) -> Distance: ...

    @property
    def lines_per_inch(self: Self) -> LinesPerInch: ...

    @property
    def cr_insertion(self: Self) -> bool: ...

    @property
    def paper_out_sensor(self: Self) -> bool: ...

    @property
    def quality(self: Self) -> Quality: ...

    @property
    def emoji_codes(self: Self) -> bool: ...

    @property
    def language(self: Self) -> Language: ...

    @property
    def slashed_zero(self: Self) -> bool: ...

    @property
    def lf_when_line_full(self: Self) -> bool: ...

    @property
    def auto_lf_after_cr(self: Self) -> bool: ...

    @property
    def perforation_skip(self: Self) -> bool: ...

    @property
    def print_commands(self: Self) -> PrintCommands: ...

    @property
    def software_select_response(self: Self) -> bool: ...

    @property
    def include_eighth_data_bit(self: Self) -> bool: ...


class Formatter:
    def format_dip_switches(self: Self, dip_switches: DIPSwitchesProtocol) -> str:
        if dip_switches.switches:
            switches = dip_switches.switches
            cls = next(iter(dip_switches.switches)).__class__

            banks = [self._format_switch(sw, switches) for sw in list(cls)]
        else:
            banks = [f"{value}=OFF" for value in DIP_SWITCH_KEYS]

        return f"DIPSwitches({', '.join(banks)})"

    def _format_switch(self: Self, switch: Enum, switches: set[Enum]) -> str:
        if switch in switches:
            return f"{switch.value}=ON"
        else:
            return f"{switch.value}=OFF"

    def _encode_tab_stops(
        self: Self, pitch: Pitch, tab_stops: list[Length]
    ) -> list[Distance]:
        stops: list[Distance] = []

        for stop in tab_stops:
            if isinstance(stop, Distance):
                stops.append(stop)
            else:
                stops.append(Inch(stop / pitch.characters_per_inch))

        return stops

    def format_settings(self: Self, settings: SettingsProtocol) -> str:
        return str(
            Settings(
                left_margin=settings.left_margin,
                page_length=settings.page_length,
                pitch=settings.pitch,
                tab_stops=self._encode_tab_stops(settings.pitch, settings.tab_stops),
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
