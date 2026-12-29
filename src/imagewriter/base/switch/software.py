"""
Representations of state for both the ImageWriter II's physical DIP switches and its
in-memory software switches.
"""

from enum import Enum
from typing import Any, Self

from tabulate import tabulate

from imagewriter.base.character import Language
from imagewriter.base.print import PrintCommands
from imagewriter.base.switch.constants import LANGUAGE_LOOKUP
from imagewriter.base.switch.dip import DIPSwitches
from imagewriter.base.switch.format import format_switches


class SoftwareSwitch(Enum):
    """
    A software switch, as per Chapter 3 of the ImageWriter II Technical
    Reference Manual.
    """

    # A bank
    LANGUAGE_1 = 1
    LANGUAGE_2 = 1 << 1
    LANGUAGE_3 = 1 << 2
    # Switch A-4 not used
    SOFTWARE_SELECT_RESPONSE_DISABLED = 1 << 4
    LF_WHEN_LINE_FULL = 1 << 5
    PRINT_COMMANDS_INCLUDE_LF_FF = 1 << 6
    AUTO_LF_AFTER_CR = 1 << 7
    # B bank
    SLASHED_ZERO = 1 << 8
    # Switch B-2 not used
    PERFORATION_SKIP_DISABLED = 1 << (8 + 2)
    # Switch B-4 not used
    # Switch B-5 not used
    IGNORE_EIGHTH_DATA_BIT = 1 << (8 + 5)
    # Switch B-7 not used
    # Switch B-8 not used

    @classmethod
    def defaults(cls: type[Self], dip_switches: DIPSwitches) -> set[SoftwareSwitch]:
        """
        Returns software switches which are closed by default, as per page 32
        of the ImageWriter II Technical Reference Manual.

        Settings for language, automatic line feed and perforation skip are
        as per DIP switches.
        """

        defaults: set[SoftwareSwitch] = {
            SoftwareSwitch.SOFTWARE_SELECT_RESPONSE_DISABLED,
            SoftwareSwitch.PRINT_COMMANDS_INCLUDE_LF_FF,
            SoftwareSwitch.IGNORE_EIGHTH_DATA_BIT,
        }

        defaults |= SoftwareSwitchLanguage.closed(dip_switches.language)

        if dip_switches.auto_lf_after_cr:
            defaults.add(SoftwareSwitch.AUTO_LF_AFTER_CR)

        if not dip_switches.perforation_skip:
            defaults.add(SoftwareSwitch.PERFORATION_SKIP_DISABLED)

        return defaults

    @classmethod
    def open(cls: type[Self], switches: set[SoftwareSwitch]) -> set[SoftwareSwitch]:
        """
        Open software switches.
        """
        return set(cls) - switches


class SoftwareSwitchLanguage:
    """
    Class methods for working with language software switches.
    """

    @classmethod
    def language(cls: type[Self], switches: set[SoftwareSwitch]) -> Language:
        """
        The language that corresponds with closed switches.
        """

        key: int = 0b000
        if SoftwareSwitch.LANGUAGE_1 in switches:
            key |= 0b100
        if SoftwareSwitch.LANGUAGE_2 in switches:
            key |= 0b010
        if SoftwareSwitch.LANGUAGE_3 in switches:
            key |= 0b001

        return LANGUAGE_LOOKUP[key]

    @classmethod
    def closed(cls: type[Self], language: Language) -> set[SoftwareSwitch]:
        """
        Language switches which should be closed, as per page 32 of the
        ImageWriter II Technical Reference Manual.
        """

        return {
            Language.AMERICAN: set(),
            Language.BRITISH: {SoftwareSwitch.LANGUAGE_1, SoftwareSwitch.LANGUAGE_2},
            Language.GERMAN: {SoftwareSwitch.LANGUAGE_3},
            Language.FRENCH: {SoftwareSwitch.LANGUAGE_2, SoftwareSwitch.LANGUAGE_3},
            Language.SWEDISH: {SoftwareSwitch.LANGUAGE_1, SoftwareSwitch.LANGUAGE_3},
            Language.ITALIAN: {SoftwareSwitch.LANGUAGE_1},
            Language.SPANISH: {
                SoftwareSwitch.LANGUAGE_1,
                SoftwareSwitch.LANGUAGE_2,
                SoftwareSwitch.LANGUAGE_3,
            },
            Language.DANISH: {SoftwareSwitch.LANGUAGE_2},
        }[language]

    @classmethod
    def open(cls: type[Self], language: Language) -> set[SoftwareSwitch]:
        """
        Language switches that should be open.
        """

        return {
            SoftwareSwitch.LANGUAGE_1,
            SoftwareSwitch.LANGUAGE_2,
            SoftwareSwitch.LANGUAGE_3,
        } - cls.closed(language)


def table(switches: SoftwareSwitches) -> list[list[str]]:
    def _from_doc(name: str) -> tuple[str, str]:
        doc = getattr(switches, name).__doc__.strip()
        desc = doc.split("\n")[0]

        return (name, desc.removesuffix("."))

    fields = [
        _from_doc("language"),
        _from_doc("software_select_response_disabled"),
        _from_doc("lf_when_line_full"),
        _from_doc("print_commands"),
        _from_doc("auto_lf_after_cr"),
        _from_doc("slashed_zero"),
        _from_doc("perforation_skip_disabled"),
        _from_doc("ignore_eighth_data_bit"),
    ]

    return [
        [name, "ON" if getattr(switches, name) else "OFF", description]
        for name, description in fields
    ]


class SoftwareSwitches:
    """
    The state of software switches.
    """

    def __init__(self: Self, switches: set[SoftwareSwitch]) -> None:
        self.switches = switches

    @classmethod
    def defaults(cls: type[Self], dip_switches: DIPSwitches) -> Self:
        """
        Default switch settings, given a DIP switch configuration.
        """

        switches = SoftwareSwitch.defaults(dip_switches)
        return cls(switches)

    @property
    def language(self: Self) -> Language:
        """
        The currently active language.
        """

        return SoftwareSwitchLanguage.language(self.switches)

    @language.setter
    def language(self: Self, language: Language) -> None:
        self.switches |= SoftwareSwitchLanguage.closed(language)

    @property
    def software_select_response_disabled(self: Self) -> bool:
        """
        Whether or not software select is disabled.
        """

        return SoftwareSwitch.SOFTWARE_SELECT_RESPONSE_DISABLED in self.switches

    @software_select_response_disabled.setter
    def software_select_response_disabled(self: Self, disabled: bool) -> None:
        if disabled:
            self.switches.add(SoftwareSwitch.SOFTWARE_SELECT_RESPONSE_DISABLED)
        else:
            self.switches.discard(SoftwareSwitch.SOFTWARE_SELECT_RESPONSE_DISABLED)

    @property
    def lf_when_line_full(self: Self) -> bool:
        """
        Automatically insert line feeds when lines are full.
        """

        return SoftwareSwitch.LF_WHEN_LINE_FULL in self.switches

    @lf_when_line_full.setter
    def lf_when_line_full(self: Self, enabled: bool) -> None:
        if enabled:
            self.switches.add(SoftwareSwitch.LF_WHEN_LINE_FULL)
        else:
            self.switches.discard(SoftwareSwitch.LF_WHEN_LINE_FULL)

    @property
    def print_commands(self: Self) -> PrintCommands:
        """
        Which commands trigger printing.
        """

        return (
            PrintCommands.CR_LF_AND_FF
            if SoftwareSwitch.PRINT_COMMANDS_INCLUDE_LF_FF in self.switches
            else PrintCommands.CR_ONLY
        )

    @print_commands.setter
    def print_commands(self: Self, commands: PrintCommands) -> None:
        if commands == PrintCommands.CR_LF_AND_FF:
            self.switches.add(SoftwareSwitch.PRINT_COMMANDS_INCLUDE_LF_FF)
        else:
            self.switches.discard(SoftwareSwitch.PRINT_COMMANDS_INCLUDE_LF_FF)

    @property
    def auto_lf_after_cr(self: Self) -> bool:
        """
        Automatically insert a line feed after a carriage return.
        """

        return SoftwareSwitch.AUTO_LF_AFTER_CR in self.switches

    @auto_lf_after_cr.setter
    def auto_lf_after_cr(self: Self, enabled: bool) -> None:
        if enabled:
            self.switches.add(SoftwareSwitch.AUTO_LF_AFTER_CR)
        else:
            self.switches.discard(SoftwareSwitch.AUTO_LF_AFTER_CR)

    @property
    def slashed_zero(self: Self) -> bool:
        """
        Whether or not zeros have a slash.
        """

        return SoftwareSwitch.SLASHED_ZERO in self.switches

    @slashed_zero.setter
    def slashed_zero(self: Self, enabled: bool) -> None:
        if enabled:
            self.switches.add(SoftwareSwitch.SLASHED_ZERO)
        else:
            self.switches.discard(SoftwareSwitch.SLASHED_ZERO)

    @property
    def perforation_skip_disabled(self: Self) -> bool:
        """
        Whether or not skipping perforations on tractor feed paper is disabled.
        """

        return SoftwareSwitch.PERFORATION_SKIP_DISABLED in self.switches

    @perforation_skip_disabled.setter
    def perforation_skip_disabled(self: Self, disabled: bool) -> None:
        if disabled:
            self.switches.add(SoftwareSwitch.PERFORATION_SKIP_DISABLED)
        else:
            self.switches.discard(SoftwareSwitch.PERFORATION_SKIP_DISABLED)

    @property
    def ignore_eighth_data_bit(self: Self) -> bool:
        """
        Whether or not to ignore the eighth data bit.
        """

        return SoftwareSwitch.IGNORE_EIGHTH_DATA_BIT in self.switches

    @ignore_eighth_data_bit.setter
    def ignore_eighth_data_bit(self: Self, ignored: bool) -> None:
        if ignored:
            self.switches.add(SoftwareSwitch.IGNORE_EIGHTH_DATA_BIT)
        else:
            self.switches.discard(SoftwareSwitch.IGNORE_EIGHTH_DATA_BIT)

    @classmethod
    def replace(cls: type[Self], self: Self, **changes: Any) -> Self:
        """
        Create a new instance with updated properties.
        """

        new = cls(self.switches.copy())

        for name, value in changes.items():
            setattr(new, name, value)

        return new

    @classmethod
    def apply(cls: type[Self], self: Self, other: Self) -> None:
        """
        Apply the configuration on an instance of `SoftwareSwitches` to an existing
        instance. Used to avoid replacing an existing reference.
        """

        # maintaining the identity of switches - hold my beer
        self.switches &= set()
        self.switches |= other.switches

    def __repr__(self: Self) -> str:
        switches = [repr(switch) for switch in self.switches]
        switches.sort()

        fmt = ", ".join(switches)

        return f"SoftwareSwitches(switches={{{fmt}}})"

    def __str__(self: Self) -> str:
        switches = format_switches(SoftwareSwitch, self)

        return f"SoftwareSwitches({', '.join(switches)})"

    def format(self: Self) -> str:
        return tabulate(table(self), headers=["Name", "Value", "Description"])
