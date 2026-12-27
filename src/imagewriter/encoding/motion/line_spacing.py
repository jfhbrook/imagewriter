from typing import Self

from imagewriter.base.motion import LineSpacing, LineSpacingDistance, LineSpacingPerInch, LinesPerInch
from imagewriter.base.units import Length, length_to_int
from imagewriter.encoding.base import (
    Bytes,
    Command,
    Esc,
    esc,
    number,
)


class SetLinesPerInch(Esc):
    """
    Set lines per inch to either 6 or 8, as per page 71 of the ImageWriter
    II Technical Reference Manual.
    """

    def __init__(self: Self, lines: LinesPerInch) -> None:
        assert lines == 6 or lines == 8, "May only set 6 or 8 lines per inch"

        self._lines = lines
        code = "A" if lines == 6 else "B"
        super().__init__(code)

    def __repr__(self: Self) -> str:
        return f"SetLinesPerInch({self._lines})"


class SetDistanceBetweenLines(Bytes):
    """
    Set the distance between lines, as per page 71 of the ImageWriter II
    Technical Reference Manual.
    """

    def __init__(self: Self, distance: Length) -> None:
        dist: int = length_to_int(distance, lambda d: d.vertical)
        self.distance: int = dist

        super().__init__(esc("T") + number(dist, 2))

    def __repr__(self: Self) -> str:
        return f"SetDistanceBetweenLines({self.distance})"


def set_line_spacing(line_spacing: LineSpacing) -> Command:
    if isinstance(line_spacing, LineSpacingPerInch):
        return SetLinesPerInch(line_spacing.lines_per_inch)

    return SetDistanceBetweenLines(line_spacing.distance_between_lines)
