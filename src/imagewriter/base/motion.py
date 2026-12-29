"""
Data modeling for print head motion.
"""

from enum import Enum
from typing import Any, Literal, Self, TypeGuard

# TODO: Is this vertical resolution correct? The docs showed a resolution of 72, not 144
from imagewriter.base.units import VERTICAL_RESOLUTION, Distance, Inch

FormLength = Literal[11, 12]
LinesPerInch = Literal[6, 8]


DEFAULT_LINES_PER_INCH: LinesPerInch = 6


def is_lines_per_inch(lines_per_inch: Any) -> TypeGuard[LinesPerInch]:
    """
    Check that a value is a valid lines per inch.
    """

    return lines_per_inch == 6 or lines_per_inch == 8


def to_lines_per_inch(distance_between_lines: Distance) -> LinesPerInch:

    distance = distance_between_lines.into(Inch).vertical

    if distance == (VERTICAL_RESOLUTION // 6):
        return 6
    elif distance == (VERTICAL_RESOLUTION // 8):
        return 8

    raise ValueError("Distance between lines must be either 1/6 in or 1/8 in")


def to_distance_between_lines(lines_per_inch: LinesPerInch) -> Distance:
    return Inch(1 / lines_per_inch)


class LineFeedDirection(Enum):
    """
    The line feed direction.
    """

    FORWARD = "Forward"
    REVERSE = "Reverse"


class LineSpacingKind(Enum):
    LINES_PER_INCH = 0
    DISTANCE_BETWEEN_LINES = 1


class LineSpacing:
    def __init__(
        self: Self,
        *,
        distance_between_lines: Distance | None = None,
        lines_per_inch: LinesPerInch | None = None,
    ) -> None:
        if distance_between_lines is not None and lines_per_inch is not None:
            raise ValueError("Must set either distance_between_lines or lines_per_inch")

        self._distance_between_lines: Distance | None = distance_between_lines
        self._lines_per_inch: LinesPerInch | None = None

        if lines_per_inch is not None:
            self._lines_per_inch = lines_per_inch
        elif distance_between_lines is None:
            self._lines_per_inch = DEFAULT_LINES_PER_INCH

        if self._distance_between_lines is not None:
            self.kind = LineSpacingKind.DISTANCE_BETWEEN_LINES
        else:
            self.kind = LineSpacingKind.LINES_PER_INCH

    @property
    def distance_between_lines(self: Self) -> Distance:
        if self._lines_per_inch is not None:
            return to_distance_between_lines(self._lines_per_inch)

        assert self._distance_between_lines is not None
        return self._distance_between_lines

    @distance_between_lines.setter
    def distance_between_lines(self: Self, value: Distance) -> None:
        self._lines_per_inch = None
        self._distance_between_lines = value

    @property
    def lines_per_inch(self: Self) -> LinesPerInch:
        if self._lines_per_inch is not None:
            return self._lines_per_inch

        assert self._distance_between_lines is not None
        return to_lines_per_inch(self._distance_between_lines)

    @lines_per_inch.setter
    def lines_per_inch(self: Self, value: LinesPerInch) -> None:
        self._distance_between_lines = None
        self._lines_per_inch = value
