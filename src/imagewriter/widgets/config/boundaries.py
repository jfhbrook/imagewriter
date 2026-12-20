from typing import Self

from imagewriter.base.pitch import Pitch
from imagewriter.base.units import VERTICAL_RESOLUTION, Distance, Inch
from imagewriter.client import Client
from imagewriter.widgets.base.units import DistanceWidget


class LeftMarginWidget(DistanceWidget):
    def __init__(self: Self, client: Client) -> None:
        self._client = client
        settings = client.settings

        super().__init__(settings.left_margin, Inch(8), self._step(settings.pitch))
        self.layout.width = "50%"

    def _step(self: Self, pitch: Pitch) -> Distance:
        return Inch(1 / pitch.characters_per_inch)

    def set_pitch(self: Self, pitch: Pitch) -> None:
        self.step = self._step(pitch)

    @property
    def left_margin(self: Self) -> Distance:
        return self.distance

    @left_margin.setter
    def left_margin(self: Self, left_margin: Distance) -> None:
        self.distance = left_margin


class PageLengthWidget(DistanceWidget):
    def __init__(self: Self, client: Client) -> None:
        super().__init__(
            client.settings.page_length,
            Inch(9999 / VERTICAL_RESOLUTION),
            Inch(1 / VERTICAL_RESOLUTION),
        )
        self.layout.width = "50%"

    @property
    def page_length(self: Self) -> Distance:
        return self.distance

    @page_length.setter
    def page_length(self: Self, page_length: Distance) -> None:
        self.distance = page_length
