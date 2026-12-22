from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.units import VERTICAL_RESOLUTION, Distance, Inch
from imagewriter.client import Client
from imagewriter.widgets.base.units import DistanceWidget
from imagewriter.widgets.toolkit import YesNoWidget


class DistanceBetweenLinesWidget(DistanceWidget):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        super().__init__(
            settings.distance_between_lines,
            Inch(99 / VERTICAL_RESOLUTION),
            Inch(1 / VERTICAL_RESOLUTION),
        )

    @property
    def distance_between_lines(self: Self) -> Distance:
        return self.distance

    @distance_between_lines.setter
    def distance_between_lines(self: Self, distance_between_lines: Distance) -> None:
        self.distance = distance_between_lines


class LinesPerInchWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "8" if settings.lines_per_inch > 7 else "6"

        super().__init__(
            options=["6", "8"],
            value=value,
            description="",
            disabled=False,
            layout=widgets.Layout(width="100px"),
        )

    @property
    def lines_per_inch(self: Self) -> int:
        value = self.value if self.value else "6"
        return int(value)

    @lines_per_inch.setter
    def lines_per_inch(self: Self, lines_per_inch: int) -> None:
        self.value = lines_per_inch


class LineSpacingWidget(widgets.HBox):
    DISTANCE_BETWEEN_LINES = "Distance between Lines"
    LINES_PER_INCH = "Lines per Inch"

    def __init__(self: Self, client: Client) -> None:
        self._distance_between_lines_widget = DistanceBetweenLinesWidget(client)
        self._lines_per_inch_widget = LinesPerInchWidget(client)

        self._selector_widget = widgets.Dropdown(
            options=[self.DISTANCE_BETWEEN_LINES, self.LINES_PER_INCH],
            value=self.DISTANCE_BETWEEN_LINES,
            description="",
            layout=widgets.Layout(width="200px"),
        )

        self._stack = widgets.Stack(
            [
                self._distance_between_lines_widget,
                self._lines_per_inch_widget,
            ],
            selected_index=0,
        )

        super().__init__(
            [widgets.Label("Line Spacing:"), self._selector_widget, self._stack]
        )

        self._selector_widget.observe(self._select, names="value")

    def _select(self: Self, change: str) -> None:
        if self._selector_widget.value == self.DISTANCE_BETWEEN_LINES:
            self._stack.selected_index = 0
        else:
            self._stack.selected_index = 1

    @property
    def distance_between_lines(self: Self) -> Distance:
        if self._stack.selected_index == 0:
            return self._distance_between_lines_widget.distance_between_lines
        # TODO: Push into main
        return Inch(1 / self._lines_per_inch_widget.lines_per_inch)

    @distance_between_lines.setter
    def distance_between_lines(self: Self, distance_between_lines: Distance) -> None:
        self._distance_between_lines_widget.distance_between_lines = (
            distance_between_lines
        )
        # TODO: push into main
        self._lines_per_inch_widget.lines_per_inch = int(
            72 / distance_between_lines.points
        )

    @property
    def lines_per_inch(self: Self) -> float:
        if self._stack.selected_index == 0:
            # TODO: push into main
            return (
                72 / self._distance_between_lines_widget.distance_between_lines.points
            )
        return self._lines_per_inch_widget.lines_per_inch

    @lines_per_inch.setter
    def lines_per_inch(self: Self, lines_per_inch: int) -> None:
        # TODO: push into main
        self._lines_per_inch_widget.lines_per_inch = lines_per_inch
        self._distance_between_lines = Inch(1 / lines_per_inch)


class LFWhenLineFullWidget(YesNoWidget):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        super().__init__(
            description="Line Feed when Line Full:",
        )

        self.yes_no = settings.lf_when_line_full


class AutoLFAfterCRWidget(YesNoWidget):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        super().__init__(
            description="Line Feed after Carriage Return:",
        )

        self.yes_no = settings.auto_lf_after_cr


class CRInsertionWidget(YesNoWidget):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        super().__init__(
            description="Carriage Return Insertion:",
        )

        self.yes_no = settings.cr_insertion


class PerforationSkipWidget(YesNoWidget):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        super().__init__(description="Perforation Skip:")

        self.yes_no = settings.perforation_skip
