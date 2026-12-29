from typing import Any, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.motion import LineSpacing, LineSpacingKind, LinesPerInch
from imagewriter.base.units import VERTICAL_RESOLUTION, Distance, Inch
from imagewriter.client import Client
from imagewriter.widgets.base.units import DistanceWidget
from imagewriter.widgets.toolkit import Label, YesNoWidget


class DistanceBetweenLinesWidget(DistanceWidget):
    MIN = Inch(0)
    MAX = Inch(99 / VERTICAL_RESOLUTION)
    STEP = Inch(1 / VERTICAL_RESOLUTION)

    def __init__(self: Self, line_spacing: LineSpacing) -> None:
        super().__init__(
            line_spacing.distance_between_lines,
            min=self.MIN,
            max=self.MAX,
            step=self.STEP,
        )


class LinesPerInchWidget(widgets.Dropdown):
    SIX = "6"
    EIGHT = "8"

    def __init__(self: Self, line_spacing: LineSpacing) -> None:
        value: LinesPerInch = 6

        try:
            value = line_spacing.lines_per_inch
        except ValueError:
            pass

        super().__init__(
            options=[self.SIX, self.EIGHT],
            value=self._selector(value),
            description="",
            disabled=False,
            layout=widgets.Layout(width="100px"),
        )

    def _selector(self: Self, value: LinesPerInch) -> str:
        return self.SIX if value == 6 else self.EIGHT

    def _value(self: Self, value: str) -> LinesPerInch:
        if value == self.SIX:
            return 6
        elif value == self.EIGHT:
            return 8

        raise AssertionError(f"{self.value} must be 6 or 8")

    @property
    def setting(self: Self) -> LinesPerInch:
        return self._value(self.value)

    @setting.setter
    def setting(self: Self, value: LinesPerInch) -> None:
        self.value = str(value)


class LineSpacingWidget(widgets.HBox):
    DISTANCE_BETWEEN_LINES = "Distance between Lines"
    LINES_PER_INCH = "Lines per Inch"

    DISTANCE_BETWEEN_LINES_INDEX = 0
    LINES_PER_INCH_INDEX = 1

    def __init__(self: Self, client: Client) -> None:
        self.client = client

        line_spacing = client.config.line_spacing

        assert line_spacing is not None

        self.distance_between_lines = DistanceBetweenLinesWidget(line_spacing)
        self.lines_per_inch = LinesPerInchWidget(line_spacing)

        self.selector = widgets.Dropdown(
            options=[self.DISTANCE_BETWEEN_LINES, self.LINES_PER_INCH],
            value=self._selector(line_spacing),
            description="",
            layout=widgets.Layout(width="200px"),
        )

        self.stack = widgets.Stack(
            [
                self.distance_between_lines,
                self.lines_per_inch,
            ],
            selected_index=self._index(line_spacing),
        )

        super().__init__([Label("Line Spacing:"), self.selector, self.stack])

        self.selector.observe(self._on_select, names="value")

        self.distance_between_lines.on_change = lambda value: self._on_change()
        self.lines_per_inch.observe(lambda change: self._on_change(), names="value")

    def _selector(self: Self, line_spacing: LineSpacing) -> str:
        if line_spacing.kind == LineSpacingKind.LINES_PER_INCH:
            return self.LINES_PER_INCH
        return self.DISTANCE_BETWEEN_LINES

    def _index(self: Self, line_spacing: LineSpacing) -> int:
        if line_spacing.kind == LineSpacingKind.LINES_PER_INCH:
            return self.LINES_PER_INCH_INDEX
        return self.DISTANCE_BETWEEN_LINES_INDEX

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        if change["new"] == self.DISTANCE_BETWEEN_LINES:
            self.stack.selected_index = self.DISTANCE_BETWEEN_LINES_INDEX
        else:
            self.stack.selected_index = self.LINES_PER_INCH_INDEX

    def _on_change(self: Self) -> None:
        self.client.update_config(line_spacing=self.setting)

    @property
    def setting(self: Self) -> LineSpacing:
        distance_between_lines: Distance | None = None
        lines_per_inch: LinesPerInch | None = None

        if self.stack.selected_index == self.DISTANCE_BETWEEN_LINES_INDEX:
            distance_between_lines = self.distance_between_lines.distance
        else:
            lines_per_inch = self.lines_per_inch.setting

        return LineSpacing(
            distance_between_lines=distance_between_lines, lines_per_inch=lines_per_inch
        )

    @setting.setter
    def setting(self: Self, value: LineSpacing) -> None:
        is_lines_per_inch = value.kind == LineSpacingKind.LINES_PER_INCH

        self.stack.selected_index = (
            self.LINES_PER_INCH_INDEX
            if is_lines_per_inch
            else self.DISTANCE_BETWEEN_LINES_INDEX
        )

        try:
            self.lines_per_inch.setting = value.lines_per_inch
        except ValueError:
            pass

        self.distance_between_lines.distance = value.distance_between_lines


class LFWhenLineFullWidget(YesNoWidget):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.lf_when_line_full is not None

        super().__init__(
            value=client.config.lf_when_line_full,
            description="LF when Line Full:",
        )

    def on_change(self: Self, value: bool) -> None:
        self.client.update_config(lf_when_line_full=value)


class AutoLFAfterCRWidget(YesNoWidget):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.auto_lf_after_cr is not None

        super().__init__(
            value=client.config.auto_lf_after_cr,
            description="Automatic LF after CR:",
        )

    def on_change(self: Self, value: bool) -> None:
        self.client.update_config(auto_lf_after_cr=value)


class CRInsertionWidget(YesNoWidget):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.cr_insertion is not None

        super().__init__(
            value=client.config.cr_insertion,
            description="CR Insertion:",
        )

    def on_change(self: Self, value: bool) -> None:
        self.client.update_config(cr_insertion=value)


class PerforationSkipWidget(YesNoWidget):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.perforation_skip is not None

        super().__init__(
            value=client.config.perforation_skip, description="Perforation Skip:"
        )

    def on_change(self: Self, value: bool) -> None:
        self.client.update_config(perforation_skip=value)
