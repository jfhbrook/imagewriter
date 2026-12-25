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
            settings.left_margin,
            min=Inch(0),
            max=Inch(8),
            step=self._step(settings.pitch),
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

    MIN = Inch(0)
    MAX = Inch(9999 / VERTICAL_RESOLUTION)
    STEP = Inch(1 / VERTICAL_RESOLUTION)

    def __init__(self: Self, client: Client) -> None:
        self.client = client
        config = client.config

        assert config.page_length is not None

        self.selector = widgets.Dropdown(
            options=[self.ELEVEN, self.TWELVE, self.CUSTOM],
            value=self._selector(config.page_length),
            description="",
            layout=widgets.Layout(width="100px"),
        )

        self.distance = DistanceWidget(
            config.page_length,
            min=self.MIN,
            max=self.MAX,
            step=self.STEP,
            layout=widgets.Layout(display="none"),
        )

        self.selector.observe(self._on_select, names="value")

        super().__init__([Label("Page Length:"), self.selector, self.distance])

    @classmethod
    def _selector(cls: type[Self], value: Distance) -> str:
        if value == Inch(11):
            return cls.ELEVEN
        elif value == Inch(12):
            return cls.TWELVE
        return cls.CUSTOM

    @property
    def setting(self: Self) -> Distance:
        value = self.selector.value
        if value == self.ELEVEN:
            return Inch(11)

        if value == self.TWELVE:
            return Inch(12)

        return self.distance.distance

    @setting.setter
    def setting(self: Self, value: Distance) -> None:
        self.selector.value = self._selector(value)
        self.distance.distance = value

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        self._display(change["new"] == self.CUSTOM)

    def _display(self: Self, display: bool) -> None:
        self.distance.layout.display = "flex" if display else "none"
