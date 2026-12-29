from collections.abc import Iterator
from enum import Enum
from typing import Any, Self

from tabulate import tabulate

from imagewriter.base.character import Language
from imagewriter.base.motion import FormLength
from imagewriter.base.pitch import Pitch
from imagewriter.base.switch.constants import (
    BAUD_RATE_LOOKUP,
    LANGUAGE_LOOKUP,
    PITCH_LOOKUP,
)
from imagewriter.base.switch.format import format_switches
from imagewriter.serial import BaudRate, SerialProtocol


class DIPSwitch(Enum):
    """
    A DIP switch.
    """

    LANGUAGE_1 = "1-1"
    LANGUAGE_2 = "1-2"
    LANGUAGE_3 = "1-3"
    FORM_LENGTH = "1-4"
    PERFORATION_SKIP = "1-5"
    PITCH_1 = "1-6"
    PITCH_2 = "1-7"
    AUTO_LF_AFTER_CR = "1-8"
    BAUD_RATE_1 = "2-1"
    BAUD_RATE_2 = "2-2"
    PROTOCOL = "2-3"
    OPTION_CARD = "2-4"


DIP_SWITCH_DESCRIPTIONS: dict[DIPSwitch, str] = {
    DIPSwitch.LANGUAGE_1: "Language 1",
    DIPSwitch.LANGUAGE_2: "Language 2",
    DIPSwitch.LANGUAGE_3: "Language 3",
    DIPSwitch.FORM_LENGTH: "Form length",
    DIPSwitch.PERFORATION_SKIP: "Perforation skip",
    DIPSwitch.PITCH_1: "Pitch 1",
    DIPSwitch.PITCH_2: "Pitch 2",
    DIPSwitch.AUTO_LF_AFTER_CR: "Automatic line feed after carriage return",
    DIPSwitch.BAUD_RATE_1: "Baud rate 1",
    DIPSwitch.BAUD_RATE_2: "Baud rate 2",
    DIPSwitch.PROTOCOL: "Serial protocol",
    DIPSwitch.OPTION_CARD: "Option card",
}


def table(switches: DIPSwitches) -> list[list[str]]:
    def row(switch: DIPSwitch) -> list[str]:
        if switch in switches.switches:
            value = "ON"
        else:
            value = "OFF"

        description = DIP_SWITCH_DESCRIPTIONS[switch]

        return [switch.value, value, description]

    return [row(sw) for sw in list(DIPSwitch)]


class DIPSwitches:
    """
    DIP switch settings, as per Chapter 2 of the ImageWriter II Technical
    Reference Manual

    This class wraps a set of DIPSwitch and exposes semantic properties encoded
    by those switches.
    """

    def __init__(self: Self, switches: set[DIPSwitch]) -> None:
        self.switches = switches

    def add(self: Self, value: DIPSwitch) -> Self:
        switches = set(self.switches)
        switches.add(value)
        return self.__class__(switches)

    def remove(self: Self, value: DIPSwitch) -> Self:
        switches = set(self.switches)
        switches.remove(value)
        return self.__class__(switches)

    def discard(self: Self, value: DIPSwitch) -> Self:
        switches = set(self.switches)
        switches.discard(value)
        return self.__class__(switches)

    def __contains__(self: Self, value: Any) -> bool:
        return value in self.switches

    def __eq__(self: Self, other: object) -> bool:
        if not isinstance(other, DIPSwitches):
            return False
        return self.switches == other.switches

    def __iter__(self: Self) -> Iterator[DIPSwitch]:
        switches = list(self.switches)
        switches.sort(key=lambda sw: sw.value)
        return iter(switches)

    @property
    def language(self: Self) -> Language:
        """
        The default language.
        """

        key: int = 0b000
        if DIPSwitch.LANGUAGE_1 in self.switches:
            key |= 0b100
        if DIPSwitch.LANGUAGE_2 in self.switches:
            key |= 0b010
        if DIPSwitch.LANGUAGE_3 in self.switches:
            key |= 0b001

        return LANGUAGE_LOOKUP[key]

    @property
    def form_length(self: Self) -> FormLength:
        """
        The default form length.
        """

        return 12 if DIPSwitch.FORM_LENGTH in self.switches else 11

    @property
    def perforation_skip(self: Self) -> bool:
        """
        Whether or not to skip paper perforations.
        """

        return DIPSwitch.PERFORATION_SKIP in self.switches

    @property
    def pitch(self: Self) -> Pitch:
        """
        The default pitch.
        """

        key: int = 0b00
        if DIPSwitch.PITCH_1 in self.switches:
            key |= 0b10
        if DIPSwitch.PITCH_2 in self.switches:
            key |= 0b01

        return PITCH_LOOKUP[key]

    @property
    def auto_lf_after_cr(self: Self) -> bool:
        """
        Whether or not to automatically insert a line feed after a carriage return.
        """

        return DIPSwitch.AUTO_LF_AFTER_CR in self.switches

    @property
    def baud_rate(self: Self) -> BaudRate:
        """
        The printer baud rate.
        """

        key: int = 0b00
        if DIPSwitch.BAUD_RATE_1 in self.switches:
            key |= 0b10
        if DIPSwitch.BAUD_RATE_2 in self.switches:
            key |= 0b01

        return BAUD_RATE_LOOKUP[key]

    @property
    def protocol(self: Self) -> SerialProtocol:
        """
        Whether or not to use hardware or software flow control.
        """

        return (
            SerialProtocol.XONXOFF
            if DIPSwitch.PROTOCOL in self.switches
            else SerialProtocol.HARDWARE_HANDSHAKE
        )

    @classmethod
    def defaults(cls: type[Self]) -> Self:
        """
        The factory default DIP switch settings for printers sold in
        North America, as per Chapter 2 of the ImageWriter II Technical
        Reference Manual.
        """

        return cls({DIPSwitch.PITCH_1, DIPSwitch.BAUD_RATE_1, DIPSwitch.BAUD_RATE_2})

    def __repr__(self: Self) -> str:
        switches = [repr(switch) for switch in self.switches]
        switches.sort()

        fmt = ", ".join(switches)

        return f"DIPSwitches(switches={{{fmt}}})"

    def __str__(self: Self) -> str:
        switches = format_switches(DIPSwitch, self)

        return f"DIPSwitches({', '.join(switches)})"

    def format(self: Self) -> str:
        return tabulate(table(self), headers=["Position", "Status", "Description"])
