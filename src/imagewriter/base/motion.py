"""
Data modeling for print head motion.
"""

from enum import Enum
from typing import Any, Literal, Protocol, Self, TypeGuard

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


class LineFeedDirection(Enum):
    """
    The line feed direction.
    """

    FORWARD = "Forward"
    REVERSE = "Reverse"


def line_spacing(
    distance_between_lines: Distance | None = None,
    lines_per_inch: LinesPerInch | None = None,
) -> LineSpacing:
    if distance_between_lines is not None and lines_per_inch is not None:
        raise ValueError("Must set either distance_between_lines or lines_per_inch")

    if lines_per_inch is not None:
        return LineSpacingPerInch(lines_per_inch)
    elif distance_between_lines is None:
        return LineSpacingPerInch(DEFAULT_LINES_PER_INCH)
    else:
        return LineSpacingDistance(distance_between_lines)


class LineSpacing(Protocol):
    @property
    def distance_between_lines(self: Self) -> Distance: ...

    @property
    def lines_per_inch(self: Self) -> LinesPerInch: ...


class LineSpacingDistance(LineSpacing):
    def __init__(
        self: Self,
        value: Distance
    ) -> None:
        self.value = value

    @property
    def distance_between_lines(self: Self) -> Distance:
        return self.value

    @property
    def lines_per_inch(self: Self) -> LinesPerInch:
        distance = self.value.into(Inch).vertical

        if distance == (6 * VERTICAL_RESOLUTION):
            return 6
        elif distance == (8 * VERTICAL_RESOLUTION):
            return 8

        raise ValueError("Distance between lines must be either 1/6 in or 1/8 in")


class LineSpacingPerInch(LineSpacing):
    def __init__(
        self: Self,
        value: LinesPerInch
    ) -> None:
        self.value: LinesPerInch = value

    @property
    def distance_between_lines(self: Self) -> Distance:
        return Inch(1 / self.value)

    @property
    def lines_per_inch(self: Self) -> LinesPerInch:
        return self.value
