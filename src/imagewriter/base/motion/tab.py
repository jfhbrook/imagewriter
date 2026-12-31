from collections.abc import Iterator, Sequence
from typing import Self, cast

from imagewriter.base.boundaries import PAGE_WIDTH
from imagewriter.base.pitch import Pitch
from imagewriter.base.units import Distance, Inch

MAX_TAB_STOPS = 32


RawTabStop = int


class DistanceTabStop:
    """
    A validated tab stops, as per page 65 of the ImageWriter II Technical Reference
    Manual.
    """

    def __init__(
        self: Self, stop: Distance, pitch: Pitch, index: int | None = None
    ) -> None:
        self.index = index
        self.pitch = pitch
        self.value = int(stop.inches * pitch.characters_per_inch)
        self._distance_cls = stop.__class__

        self._validate()

    def distance(self: Self, cls: type[Distance] | None = None) -> Distance:
        """
        The tab stop's distance in units.
        """

        _cls = cls if cls is not None else self._distance_cls

        return Inch(self.value / self.pitch.characters_per_inch).into(_cls)

    def _validate(self: Self) -> None:
        inches = self.distance()

        if inches > PAGE_WIDTH:
            index = f" {self.index} " if self.index is None else " "
            raise ValueError(f"Tab stop{index}must be under {PAGE_WIDTH} (is {inches})")

    def __str__(self: Self) -> str:
        return f"TabStop({self.distance()}, pitch={self.pitch})"


TabStop = RawTabStop | DistanceTabStop


def tab_stop(stop: Distance | int, pitch: Pitch | None, index: int) -> TabStop:
    if isinstance(stop, Distance):
        assert pitch is not None
        return DistanceTabStop(stop, pitch, index)
    return stop


def tab_stop_value(stop: TabStop) -> int:
    if isinstance(stop, DistanceTabStop):
        return stop.value
    return stop


class DistanceTabStops:
    """
    Validated tab stops, as per page 65 of the ImageWriter II Technical Reference
    Manual.
    """

    def __init__(
        self: Self, stops: Sequence[Distance | int], pitch: Pitch | None = None
    ) -> None:
        self.stops = sorted(
            [tab_stop(stop, pitch, index=i) for i, stop in enumerate(stops)],
            key=tab_stop_value,
        )

        self.pitch = pitch

        self._validate()

    def _validate(self: Self) -> None:
        count = len(self.stops)

        if count > MAX_TAB_STOPS:
            raise ValueError(
                f"There may only be up to {MAX_TAB_STOPS} tab stops (have {count})"
            )

    def __iter__(self: Self) -> Iterator:
        return iter(self.stops)

    def __str__(self: Self) -> str:
        return f"TabStops({self.stops}, pitch={self.pitch})"


TabStops = list[RawTabStop] | DistanceTabStops


def tab_stops(stops: list[Distance | int], pitch: Pitch | None = None) -> TabStops:
    if all(isinstance(st, int) for st in stops):
        return cast(list[RawTabStop], stops)

    return DistanceTabStops(stops, pitch)
