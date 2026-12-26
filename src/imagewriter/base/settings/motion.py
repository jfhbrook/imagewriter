from enum import Enum
from typing import Self

from imagewriter.base.motion import (
    DEFAULT_LINES_PER_INCH,
    LinesPerInch,
    to_distance_between_lines,
    to_lines_per_inch,
)
from imagewriter.base.units import Distance


class LineSpacingKind(Enum):
    LINES_PER_INCH = 0
    DISTANCE_BETWEEN_LINES = 1


class LineSpacing:
    def __init__(
        self: Self,
        distance_between_lines: Distance | None,
        lines_per_inch: LinesPerInch | None,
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
