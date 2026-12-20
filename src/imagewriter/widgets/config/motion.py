from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.units import VERTICAL_RESOLUTION, Distance, Inch
from imagewriter.client import Client
from imagewriter.widgets.base.units import DistanceWidget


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
            options=["6", "8"], value=value, description="", disabled=False
        )

    @property
    def lines_per_inch(self: Self) -> int:
        value = self.value if self.value else "6"
        return int(value)

    @lines_per_inch.setter
    def lines_per_inch(self: Self, lines_per_inch: int) -> None:
        self.value = lines_per_inch


class LineSpacingWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        self._distance_between_lines_widget = DistanceBetweenLinesWidget(client)
        self._lines_per_inch_widget = LinesPerInchWidget(client)

        self._selector_widget = widgets.Dropdown(
            options=["Dist bt Lines", "Lines per In"],
            value="Dist bt Lines",
            description="",
        )

        self._stack = widgets.Stack(
            [
                self._distance_between_lines_widget,
                self._lines_per_inch_widget,
            ],
            selected_index=0,
        )

        super().__init__([self._selector_widget, self._stack])

        self._selector_widget.observe(self._select, names="value")

    def _select(self: Self, change: str) -> None:
        if self._selector_widget.value == "Dist bt Lines":
            self._stack.selected_index = 0
        else:
            self._stack.selected_index = 1

    @property
    def distance_between_lines(self: Self) -> Distance:
        if self._stack.selected_index == 0:
            return self._distance_between_lines_widget.distance_between_lines
        return Inch(1 / self._lines_per_inch_widget.lines_per_inch)

    @distance_between_lines.setter
    def distance_between_lines(self: Self, distance_between_lines: Distance) -> None:
        self._distance_between_lines_widget.distance_between_lines = (
            distance_between_lines
        )
        self._lines_per_inch_widget.lines_per_inch = int(
            72 / distance_between_lines.points
        )

    @property
    def lines_per_inch(self: Self) -> float:
        if self._stack.selected_index == 0:
            return (
                72 / self._distance_between_lines_widget.distance_between_lines.points
            )
        return self._lines_per_inch_widget.lines_per_inch

    @lines_per_inch.setter
    def lines_per_inch(self: Self, lines_per_inch: int) -> None:
        self._lines_per_inch_widget.lines_per_inch = lines_per_inch
        self._distance_between_lines = Inch(1 / lines_per_inch)


class LFWhenLineFullWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Yes" if settings.lf_when_line_full else "No"
        super().__init__(
            options=[
                "No",
                "Yes",
            ],
            value=value,
            description="LF when full:",
            disabled=False,
        )

    @property
    def lf_when_line_full(self: Self) -> bool:
        return self.value == "Yes"

    @lf_when_line_full.setter
    def lf_when_line_full(self: Self, lf_when_line_full: bool) -> None:
        self.value = "Yes" if lf_when_line_full else "No"


class AutoLFAfterCRWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Yes" if settings.auto_lf_after_cr else "No"
        super().__init__(
            options=["Yes", "No"],
            value=value,
            description="LF after CR:",
            disabled=False,
        )

    @property
    def auto_lf_after_cr(self: Self) -> bool:
        return self.value == "Yes"

    @auto_lf_after_cr.setter
    def auto_lf_after_cr(self: Self, auto_lf_after_cr: bool) -> None:
        self.value = "Yes" if auto_lf_after_cr else "No"


class CRInsertionWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Yes" if settings.cr_insertion else "No"
        super().__init__(
            options=["Yes", "No"],
            value=value,
            description="CR Insert:",
            disabled=False,
        )

    @property
    def cr_insertion(self: Self) -> bool:
        return self.value == "Yes"

    @cr_insertion.setter
    def cr_insertion(self: Self, cr_insertion: bool) -> None:
        self.value = "Yes" if cr_insertion else "No"


class PerforationSkipWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Yes" if settings.perforation_skip else "No"
        super().__init__(
            options=["Yes", "No"],
            value=value,
            description="",
        )

    @property
    def perforation_skip(self: Self) -> bool:
        return self.value == "Yes"

    @perforation_skip.setter
    def perforation_skip(self: Self, perforation_skip: bool) -> None:
        self.value = "Yes" if perforation_skip else "No"
