"""
Data modeling for print head motion.
"""

from enum import Enum
from typing import Any, Literal, TypeGuard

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

    if distance == (6 * VERTICAL_RESOLUTION):
        return 6
    elif distance == (8 * VERTICAL_RESOLUTION):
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
