from typing import Any, Self

from imagewriter.base.motion import LineSpacing, LinesPerInch
from imagewriter.base.units import Distance


class LineSpacingConfig(LineSpacing):
    def __init__(self: Self, config: Any) -> None:
        self.config = config

        super().__init__(
            distance_between_lines=config.distance_between_lines,
            lines_per_inch=config.lines_per_inch,
        )

    @property
    def distance_between_lines(self: Self) -> Distance:
        return super().distance_between_lines

    @distance_between_lines.setter
    def distance_between_lines(self: Self, value: Distance) -> None:
        self._lines_per_inch = None
        self.config.lines_per_inch = None
        self._distance_between_lines = value
        self.config.distance_between_lines = value

    @property
    def lines_per_inch(self: Self) -> LinesPerInch:
        return super().lines_per_inch

    @lines_per_inch.setter
    def lines_per_inch(self: Self, value: LinesPerInch) -> None:
        self._distance_between_lines = None
        self.config.distance_between_lines = None
        self._lines_per_inch = value
        self.config.lines_per_inch = value
