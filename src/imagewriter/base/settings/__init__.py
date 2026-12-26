from typing import Any, Self

from imagewriter.base.character import Language
from imagewriter.base.motion import LinesPerInch
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.settings.format import SettingsFormatter
from imagewriter.base.settings.motion import LineSpacing, LineSpacingKind
from imagewriter.base.switch import DIPSwitches, SoftwareSwitches
from imagewriter.base.units import Distance, Inch, Length

__all__: list[str] = ["LineSpacing", "LineSpacingKind", "Settings"]


class Settings:
    """
    ImageWriter II global settings.

    These settings include those controlled by software switches. However, they also
    include other settings managed through separate commands (such as pitch), as well
    as some attributes only relevant to this Python package.

    This class is typically used not to track the current state of the printer, but the
    intended state of the printer at the start of a print job. These settings are
    typically passed to `imagewriter.encoding.settings.apply_settings` to ensure they
    are active.

    Note that some default configuration is set through DIP switches, despite not being
    configured through software switches.

    Attributes:
        software_switches: The underlying software switches.
        left_margin: The configured size of the left margin.
        page_length: The configured length of a page (11 or 12 inches).
        pitch: The configured pitch.
        tab_stops: The configured tab stops.
        line_spacing: Line spacing, specified in either lines per inch or distance between lines
        cr_insertion: Whether or not to insert carriage returns when encountering a
            line feed.
        paper_out_sensor: Whether or not the printer enters select mode when paper runs
            out.
        quality: The configured print quality.
        emoji_codes: Whether or not character encoding respects Slack style emoji
            codes.
    """

    def __init__(
        self: Self,
        dip_switches: DIPSwitches,
        software_switches: SoftwareSwitches,
        left_margin: Distance | None = None,
        page_length: Distance | None = None,
        pitch: Pitch | None = None,
        tab_stops: list[Length] | None = None,
        distance_between_lines: Distance | None = None,
        lines_per_inch: LinesPerInch | None = None,
        cr_insertion: bool = False,
        paper_out_sensor: bool = True,
        quality: Quality = Quality.DRAFT,
        emoji_codes: bool = True,
    ) -> None:
        self._dip_switches = dip_switches
        self.software_switches = software_switches

        self.left_margin = left_margin if left_margin is not None else Inch(0)
        self.page_length: Distance = (
            page_length if page_length is not None else Inch(dip_switches.form_length)
        )
        self.pitch = pitch if pitch is not None else dip_switches.pitch
        self.tab_stops = tab_stops if tab_stops is not None else []

        self.line_spacing = LineSpacing(distance_between_lines, lines_per_inch)

        self.cr_insertion = cr_insertion
        self.paper_out_sensor = paper_out_sensor
        self.quality = quality
        self.emoji_codes = emoji_codes

    @property
    def language(self: Self) -> Language:
        """
        The configured language.
        """

        return self.software_switches.language

    @language.setter
    def language(self: Self, language: Language) -> None:
        self.software_switches.language = language

    @property
    def slashed_zero(self: Self) -> bool:
        """
        Whether or not zeros have a slash.
        """

        return self.software_switches.slashed_zero

    @slashed_zero.setter
    def slashed_zero(self: Self, enabled: bool) -> None:
        self.software_switches.slashed_zero = enabled

    @property
    def lf_when_line_full(self: Self) -> bool:
        """
        Automatically insert line feeds when lines are full.
        """

        return self.software_switches.lf_when_line_full

    @lf_when_line_full.setter
    def lf_when_line_full(self: Self, enabled: bool) -> None:
        self.software_switches.lf_when_line_full = enabled

    @property
    def auto_lf_after_cr(self: Self) -> bool:
        """
        Automatically insert a line feed after a carriage return.
        """

        return self.software_switches.auto_lf_after_cr

    @auto_lf_after_cr.setter
    def auto_lf_after_cr(self: Self, enabled: bool) -> None:
        self.software_switches.auto_lf_after_cr = enabled

    @property
    def perforation_skip(self: Self) -> bool:
        """
        Whether or not to skip perforations on tractor feed paper.
        """

        return not self.software_switches.perforation_skip_disabled

    @perforation_skip.setter
    def perforation_skip(self: Self, enabled: bool) -> None:
        self.software_switches.perforation_skip_disabled = not enabled

    @property
    def print_commands(self: Self) -> PrintCommands:
        """
        Which commands trigger printing.
        """

        return self.software_switches.print_commands

    @print_commands.setter
    def print_commands(self: Self, commands: PrintCommands) -> None:
        self.software_switches.print_commands = commands

    @property
    def software_select_response(self: Self) -> bool:
        """
        Whether or not software select is enabled.

        Note that this is semantically the opposite of how software select response is
        tracked in software switches.
        """

        return not self.software_switches.software_select_response_disabled

    @software_select_response.setter
    def software_select_response(self: Self, enabled: bool) -> None:
        self.software_switches.software_select_response_disabled = not enabled

    @property
    def include_eighth_data_bit(self: Self) -> bool:
        """
        Whether or not to include the eighth data bit.

        Note that this is semantically the opposite of how the treatment of the eighth
        data bit is tracked in software switches.
        """

        return not self.software_switches.ignore_eighth_data_bit

    @include_eighth_data_bit.setter
    def include_eighth_data_bit(self: Self, enabled: bool) -> None:
        self.software_switches.ignore_eighth_data_bit = not enabled

    @property
    def distance_between_lines(self: Self) -> Distance:
        """
        The distance between lines.
        """

        return self.line_spacing.distance_between_lines

    @distance_between_lines.setter
    def distance_between_lines(self: Self, value: Distance) -> None:
        self.line_spacing.distance_between_lines = value

    @property
    def lines_per_inch(self: Self) -> LinesPerInch:
        """
        The amount of lines per inch.
        """

        return self.line_spacing.lines_per_inch

    @lines_per_inch.setter
    def lines_per_inch(self: Self, value: LinesPerInch) -> None:
        self.line_spacing.lines_per_inch = value

    def __str__(self: Self) -> str:
        return SettingsFormatter.string(self)

    def format(self: Self) -> str:
        return SettingsFormatter.table(self)

    @classmethod
    def replace(cls: type[Self], self: Self, **changes: Any) -> Self:
        """
        Create a new instance with updated properties.
        """

        lines_per_inch = self.line_spacing._lines_per_inch
        distance_between_lines = self.line_spacing._distance_between_lines

        new = cls(
            dip_switches=self._dip_switches,
            software_switches=SoftwareSwitches.replace(self.software_switches),
            left_margin=self.left_margin,
            page_length=self.page_length,
            pitch=self.pitch,
            tab_stops=self.tab_stops,
            lines_per_inch=lines_per_inch,
            distance_between_lines=distance_between_lines,
            cr_insertion=self.cr_insertion,
            paper_out_sensor=self.paper_out_sensor,
            quality=self.quality,
            emoji_codes=self.emoji_codes,
        )

        for name, value in changes.items():
            setattr(new, name, value)

        return new

    @classmethod
    def apply(cls: type[Self], self: Self, other: Self) -> None:
        """
        Apply the settings on an instance of `Settings` to an existing instance. Used
        to avoid replacing an existing settings reference.
        """

        SoftwareSwitches.apply(self.software_switches, other.software_switches)

        self.left_margin = other.left_margin
        self.page_length = other.page_length
        self.pitch = other.pitch
        self.tab_stops = other.tab_stops
        self.distance_between_lines = other.distance_between_lines
        self.cr_insertion = other.cr_insertion
        self.paper_out_sensor = other.paper_out_sensor
        self.quality = other.quality
        self.emoji_codes = other.emoji_codes
