from collections.abc import Sequence
from typing import Self

from imagewriter.base.boundaries import PAGE_WIDTH
from imagewriter.base.pitch import Pitch
from imagewriter.base.units import CharacterCount, Distance

MAX_TAB_STOPS = 32


class TabStop(CharacterCount):
    """
    A tab stop. A tab stop may either be a distance or a character count.

    Tab stops are documented on page 65 of the Imagewriter II Technical
    Reference Manual.
    """

    def __init__(
        self: Self, value: Distance | int, pitch: Pitch, index: int | None = None
    ) -> None:
        if isinstance(value, Distance):
            count = CharacterCount.from_(value, pitch=pitch)
        else:
            count = CharacterCount(value, pitch=pitch)

        super().__init__(count.value, pitch)

        self.validate(index)

    def validate(self: Self, index: int | None = None) -> None:
        """
        Validate a tab stop. Tab stops must be less than the width of the page in
        characters.
        """

        if self > PAGE_WIDTH:
            raise ValueError(
                "Tab stop"
                + (f" {index}" if index is not None else " ")
                + "must be under {PAGE_WIDTH} (is {value.inches})"
            )


def validate_tab_stop_count(stops: list[TabStop]) -> None:
    """
    Validate the total count of tab stops. The ImageWriter II only supports up to 32
    total configured tab stops.
    """

    count = len(stops)

    if count > MAX_TAB_STOPS:
        raise ValueError(
            f"There may only be up to {MAX_TAB_STOPS} tab stops (have {count})"
        )


def tab_stops(stops: Sequence[Distance | int], pitch: Pitch) -> list[TabStop]:
    """
    Convert a sequences of distances or character counts into tab stops.
    """

    _stops = sorted(
        [TabStop(stop, pitch=pitch, index=i) for i, stop in enumerate(stops)]
    )

    validate_tab_stop_count(_stops)

    return _stops


def validate_tab_stops(stops: list[TabStop]) -> None:
    """
    Validate a list of tab stops.
    """

    for stop in stops:
        stop.validate()

    validate_tab_stop_count(stops)


def change_tab_stop_pitch(stops: list[TabStop], pitch: Pitch) -> list[TabStop]:
    """
    Change the pitch across a list of tab stops.
    """

    return [stop.at(pitch) for stop in stops]
