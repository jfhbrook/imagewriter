from collections.abc import Iterator, Sequence
from typing import Self

from imagewriter.base.boundaries import PAGE_WIDTH
from imagewriter.base.pitch import Pitch
from imagewriter.base.units import Distance, Inch, Length
from imagewriter.encoding.base import Bytes, Command, Esc, LengthError, esc, number

MAX_TAB_STOPS = 32


class TabLengthError(LengthError):
    """
    An error raised when a tab character does not have a known length.
    """


class Tab(Bytes):
    """
    A tab character (\\t).
    """

    def __init__(self: Self) -> None:
        super().__init__(b"\t")

    def __repr__(self: Self) -> str:
        return "<TAB>"

    def __len__(self: Self) -> int:
        raise TabLengthError("Tab's length depends on tab stops and pitch")


TAB = Tab()


class TabStop:
    """
    A validated tab stops, as per page 65 of the ImageWriter II Technical Reference
    Manual.
    """

    def __init__(
        self: Self, stop: Length, pitch: Pitch | None = None, index: int | None = None
    ) -> None:
        self.raw = False
        self.index = index
        self._pitch = pitch

        self._distance_cls: type[Distance] | None = None

        if isinstance(stop, Distance):
            if pitch is None:
                raise ValueError("Tab stops in distances require a pitch")
            self._distance_cls = stop.__class__
            self.value = stop.characters(pitch)
        else:
            self.value = stop
            self.raw = True

        self._validate()

    @property
    def pitch(self: Self) -> Pitch:
        if self._pitch is None:
            raise ValueError("Tab stop does not have a specified pitch")
        return self._pitch

    @property
    def distance_cls(self: Self) -> type[Distance]:
        if self._distance_cls is None:
            raise ValueError("Raw tab stops do not have an inherent distance")
        return self._distance_cls

    def distance(
        self: Self, cls: type[Distance] | None = None, pitch: Pitch | None = None
    ) -> Distance:
        """
        The tab stop's distance in units.
        """

        if self.raw and pitch is None:
            raise ValueError("Must specify a pitch for raw tab stops")
        elif pitch is not None:
            raise ValueError("Distance tab stop has an inherent pitch")

        _pitch = pitch if pitch is not None else self.pitch

        _cls = cls if cls is not None else self.distance_cls

        return Inch(self.value / _pitch.characters_per_inch).into(_cls)

    def _validate(self: Self) -> None:
        if self.raw:
            return

        inches = self.distance()

        if inches > PAGE_WIDTH:
            index = f" {self.index} " if self.index is None else " "
            raise ValueError(f"Tab stop{index}must be under {PAGE_WIDTH} (is {inches})")

    def _format(self: Self) -> str:
        if self.raw:
            return str(self.value)
        else:
            return str(self.distance())

    def __str__(self: Self) -> str:
        return f"TabStop({self._format()}, pitch={self._pitch})"


class TabStops:
    """
    Validated tab stops, as per page 65 of the ImageWriter II Technical Reference
    Manual.
    """

    def __init__(
        self: Self, stops: Sequence[Length], pitch: Pitch | None = None
    ) -> None:
        self.stops = sorted(
            [TabStop(stop, pitch, index=i) for i, stop in enumerate(stops)],
            key=lambda st: st.value,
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
        stops = str([stop._format() for stop in self.stops])

        return f"TabStops({stops}, pitch={self.pitch})"


def _encode_tab_stops(tab_stops: TabStops) -> bytes:
    stops = [number(stop.value, 3) for stop in tab_stops]

    encoded: bytes = b""
    encoded += b",".join(stops)
    encoded += b"."

    return encoded


class SetManyTabs(Bytes):
    """
    Set multiple tab stops, as per page 65 of the ImageWriter II Technical
    Reference Manual.
    """

    def __init__(self: Self, stops: TabStops) -> None:
        self._stops = stops
        super().__init__(esc("(") + _encode_tab_stops(stops))

    def __repr__(self: Self) -> str:
        return f"SetManyTabs({self._stops})"


class SetOneTab(Bytes):
    """
    Set a single tab stop, as per page 65 of the ImageWriter II Technical
    Reference Manual.
    """

    def __init__(self: Self, stop: TabStop) -> None:
        self._stop = stop
        super().__init__(esc("U") + number(stop.value, 3))

    def __repr__(self: Self) -> str:
        return f"SetOneTab({self._stop})"


class ClearManyTabs(Bytes):
    """
    Clear multiple tab stops, as per page 65 of the ImageWriter II
    Technical Reference Manual.
    """

    def __init__(self: Self, stops: TabStops) -> None:
        self._stops = stops
        super().__init__(esc(")") + _encode_tab_stops(stops))

    def __repr__(self: Self) -> str:
        return f"ClearManyTabs({self._stops})"


class ClearAllTabs(Esc):
    """
    Clear all tab stops, as per page 65 of the ImageWriter II Technical
    Reference Manual.
    """

    def __init__(self: Self) -> None:
        super().__init__("0")

    def __repr__(self: Self) -> str:
        return "ClearAllTabs()"


CLEAR_ALL_TABS = ClearAllTabs()


def reset_tabs(stops: TabStops) -> list[Command]:
    """
    Clear and then set stops, effectively resetting them.

    As per page 68 of the ImageWriter II Technical Reference Manual, if
    the pitch is changed, the tab stops remain in their existing locations
    and no longer correspond to character column positions. Therefore,
    when changing the pitch, it is recommended to reset tab positions.
    """

    clear_all: Command = ClearAllTabs()
    set_many: Command = SetManyTabs(stops)

    commands: list[Command] = [clear_all]

    if stops:
        commands.append(set_many)

    return commands
