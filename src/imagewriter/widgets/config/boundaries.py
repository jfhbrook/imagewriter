from typing import Any, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.pitch import Pitch
from imagewriter.base.units import VERTICAL_RESOLUTION, Distance, Inch
from imagewriter.client import Client
from imagewriter.widgets.base.units import DistanceWidget
from imagewriter.widgets.toolkit import Label


class LeftMarginWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        self._client = client
        settings = client.settings

        self._widget = DistanceWidget(
            settings.left_margin, Inch(8), self._step(settings.pitch)
        )

        super().__init__([Label("Left Margin:"), self._widget])

    def _step(self: Self, pitch: Pitch) -> Distance:
        return Inch(1 / pitch.characters_per_inch)

    def set_pitch(self: Self, pitch: Pitch) -> None:
        self.step = self._step(pitch)

    @property
    def left_margin(self: Self) -> Distance:
        return self._widget.distance

    @left_margin.setter
    def left_margin(self: Self, left_margin: Distance) -> None:
        self._widget.distance = left_margin


class PageLengthWidget(widgets.HBox):
    ELEVEN = "11 in"
    TWELVE = "12 in"
    CUSTOM = "Custom"

    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        self._custom = False

        value: Distance = (
            settings.page_length if settings.page_length is not None else Inch(11)
        )

        self._selector_widget = widgets.Dropdown(
            options=[self.ELEVEN, self.TWELVE, self.CUSTOM],
            value=self._selector(value),
            description="",
            layout=widgets.Layout(width="100px"),
        )

        self._distance_widget = DistanceWidget(
            value,
            Inch(9999 / VERTICAL_RESOLUTION),
            Inch(1 / VERTICAL_RESOLUTION),
            layout=widgets.Layout(display="none"),
        )

        self._selector_widget.observe(self._on_select, names="value")

        super().__init__(
            [Label("Page Length:"), self._selector_widget, self._distance_widget]
        )

    @classmethod
    def _selector(cls: type[Self], value: Distance) -> str:
        if value == Inch(11):
            return cls.ELEVEN
        elif value == Inch(12):
            return cls.TWELVE
        return cls.CUSTOM

    @property
    def page_length(self: Self) -> Distance:
        value = self._selector_widget.value
        if value == self.ELEVEN:
            return Inch(11)

        if value == self.TWELVE:
            return Inch(12)

        return self._distance_widget.distance

    @page_length.setter
    def page_length(self: Self, value: Distance) -> None:
        self._selector_widget.value = self._selector(value)
        self._distance_widget.distance = value

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        if change["new"] == self.CUSTOM:
            self._distance_widget.layout.display = "flex"
        else:
            self._distance_widget.layout.display = "none"
