from typing import Self

from imagewriter.base.pitch import Pitch
from imagewriter.base.units import CharacterCount, Distance, Length
from imagewriter.encoding.base import Command, esc, number


class SetLeftMargin(Command):
    """
    Set the left margin, as per page 59 of the ImageWriter II Technical
    Reference Manual.
    """

    def __init__(self: Self, width: Length, pitch: Pitch) -> None:
        self.width = CharacterCount.from_(width, pitch)

    def __bytes__(self: Self) -> bytes:
        return esc("L") + number(self.width.value, 3)

    def __repr__(self: Self) -> str:
        return f"SetLeftMargin({self.width})"


class SetPageLength(Command):
    """
    Set the page length, as per page 61 of the ImageWriter II Technical
    Reference Manual.
    """

    def __init__(self: Self, length: Distance) -> None:
        self.length = length

    def __bytes__(self: Self) -> bytes:
        return esc("H") + number(self.length.vertical, 4)

    def __repr__(self: Self) -> str:
        return f"SetPageLength({self.length})"
