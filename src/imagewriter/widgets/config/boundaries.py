from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.pitch import Pitch
from imagewriter.base.units import VERTICAL_RESOLUTION, Distance, Inch
from imagewriter.client import Client
from imagewriter.widgets.base.units import DistanceWidget


class LeftMarginWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        self._client = client
        settings = client.settings

        self._widget = DistanceWidget(
            settings.left_margin, Inch(8), self._step(settings.pitch)
        )

        super().__init__([widgets.Label("Left Margin:"), self._widget])
        # self.layout.width = "50%"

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
    def __init__(self: Self, client: Client) -> None:

        self._widget = DistanceWidget(
            client.settings.page_length,
            Inch(9999 / VERTICAL_RESOLUTION),
            Inch(1 / VERTICAL_RESOLUTION),
        )

        super().__init__([widgets.Label("Page Length:"), self._widget])
        # self.layout.width = "50%"

    @property
    def page_length(self: Self) -> Distance:
        return self._widget.distance

    @page_length.setter
    def page_length(self: Self, page_length: Distance) -> None:
        self._widget.distance = page_length
