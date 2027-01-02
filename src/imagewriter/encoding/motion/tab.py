from collections.abc import Iterator, Sequence
from typing import Self

from imagewriter.base.motion.tab import TabStop, tab_stops, validate_tab_stop_count
from imagewriter.base.pitch import Pitch
from imagewriter.base.units import CharacterCount, Distance
from imagewriter.encoding.base import Bytes, Command, Esc, LengthError, esc, number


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


def _encode_tab_stops(tab_stops: Sequence[CharacterCount]) -> bytes:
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

    def __init__(self: Self, stops: Sequence[CharacterCount]) -> None:
        self._stops = stops
        super().__init__(esc("(") + _encode_tab_stops(stops))

    def __repr__(self: Self) -> str:
        return f"SetManyTabs({self._stops})"


class SetOneTab(Bytes):
    """
    Set a single tab stop, as per page 65 of the ImageWriter II Technical
    Reference Manual.
    """

    def __init__(self: Self, stop: CharacterCount) -> None:
        self._stop = stop
        super().__init__(esc("U") + number(stop.value, 3))

    def __repr__(self: Self) -> str:
        return f"SetOneTab({self._stop})"


class ClearManyTabs(Bytes):
    """
    Clear multiple tab stops, as per page 65 of the ImageWriter II
    Technical Reference Manual.
    """

    def __init__(self: Self, stops: Sequence[CharacterCount]) -> None:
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


class DuplicateStop(Exception):
    pass


class TabStopEncoder:
    """
    Encode mutable changes to tab stops.

    Tab stops are documented on page 65 of the ImageWriter II Technical Reference
    Manual.
    """

    def __init__(self: Self, stops: Sequence[Distance | int], pitch: Pitch) -> None:
        self.stops = tab_stops(stops, pitch=pitch)
        self.pitch = pitch

    def _find(self: Self, stop: TabStop) -> int:
        i = 0

        while i < len(self.stops):
            if self.stops[i] > stop:
                return i
            if self.stops[i] == stop:
                raise DuplicateStop

            i += 1

        return i

    def add(self: Self, stop: Distance | int) -> list[Command]:
        """
        Add a single tab stop.
        """

        _stop = TabStop(stop, self.pitch)

        try:
            i = self._find(_stop)
        except DuplicateStop:
            return []

        self.stops.insert(i, _stop)

        try:
            validate_tab_stop_count(self.stops)
        except ValueError:
            self.stops.pop(i)
            raise

        return [SetOneTab(_stop)]

    def remove(self: Self, stop: Distance | int) -> list[Command]:
        """
        Remove a single tab stop.
        """

        _stop = TabStop(stop, self.pitch)

        try:
            i = self._find(_stop)
        except DuplicateStop:
            return []

        self.stops.pop(i)

        return [ClearManyTabs([_stop])]

    def clear(self: Self) -> list[Command]:
        """
        Clear all tab stops.
        """

        self.stops = []
        return [CLEAR_ALL_TABS]

    def reset(
        self: Self, stops: Sequence[Distance | int], pitch: Pitch
    ) -> list[Command]:
        """
        Clear and then set stops, effectively resetting them.

        As per page 68 of the ImageWriter II Technical Reference Manual, if
        the pitch is changed, the tab stops remain in their existing locations
        and no longer correspond to character column positions. Therefore,
        when changing the pitch, it is recommended to reset tab positions.
        """

        _stops = tab_stops(stops, pitch)

        commands: list[Command] = [CLEAR_ALL_TABS]

        if _stops:
            commands.append(SetManyTabs(_stops))

        self.stops = _stops

        return commands

    def __iter__(self: Self) -> Iterator:
        return iter(self.stops)

    def __str__(self: Self) -> str:
        return f"TabStops({self.stops}, pitch={self.pitch})"


def reset_tabs(stops: Sequence[Distance | int], pitch: Pitch) -> list[Command]:
    encoder = TabStopEncoder([], pitch=pitch)

    return encoder.reset(stops, pitch)
