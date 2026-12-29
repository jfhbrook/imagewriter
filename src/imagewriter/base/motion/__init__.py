"""
Data modeling for print head motion.
"""

from enum import Enum
from typing import Any, Literal, TypeGuard

from imagewriter.base.motion.tab import (
    DistanceTabStop,
    RawTabStop,
    TabStop,
    TabStops,
    tab_stop,
    tab_stop_value,
    tab_stops,
)

FormLength = Literal[11, 12]
LinesPerInch = Literal[6, 8]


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
