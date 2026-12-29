from enum import Enum
from typing import Any, Protocol, Self, TypeGuard

from parsy import ParseError, alt, regex, seq, string, whitespace  # type: ignore

from imagewriter.base.motion import LineSpacing, LineSpacingKind, is_lines_per_inch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.switch import DIPSwitch, DIPSwitches
from imagewriter.base.units import Centimeter, Distance, Inch, Millimeter, Pica, Point


def is_str_list(value: Any) -> TypeGuard[list[str]]:
    return isinstance(value, list) and all(isinstance(v, str) for v in value)


class Mapper[F, T](Protocol):
    """
    An interface to a mapping class.
    """

    def from_(self: Self, value: F | None) -> T | None:
        """
        Map from a raw value to a concrete type.
        """
        ...

    def to(self: Self, value: T) -> F:
        """
        Map from a concrete type to a raw value.
        """
        ...

    # TODO: value should be Any
    def validate(self: Self, value: Any) -> None:
        """
        Validate a raw value.
        """
        ...


class EnumMapper[E: Enum](Mapper[str, E]):
    """
    A mapper between enum values and enum cases. This mapper may only be used for enums
    where the value is human-readable.
    """

    def __init__(self: Self, cls: type[E]) -> None:
        self.cls: type[E] = cls

    def from_(self: Self, value: str | None) -> E | None:
        if value is None:
            return None
        return self.cls(value)

    def to(self: Self, value: E) -> str:
        return value.value

    def validate(self: Self, value: Any) -> None:
        if value is None:
            return

        try:
            self.cls(value)
        except ValueError:
            raise ValueError(f"Value must be one of: {', '.join(self._values)}")

    @property
    def _values(self: Self) -> list[str]:
        return [str(e.value) for e in self.cls]


UNITS_MAP: dict[str, Any] = {
    "in": Inch,
    "cm": Centimeter,
    "mm": Millimeter,
    "pt": Point,
    "p": Pica,
}


class DistanceMapper(Mapper[str, Distance]):
    """
    Map between a string distance and a Distance.
    """

    parser = seq(
        regex(r"[0-9][0-9]*(\.[0-9])?").map(float) << whitespace,
        alt(*[string(name) for name in UNITS_MAP]),
    )

    def from_(self: Self, value: str | None) -> Distance | None:
        if value is None:
            return None
        try:
            v, unit = self.parser.parse(value)
        except TypeError:
            raise ValueError(f"Invalid distance {value}")

        return UNITS_MAP[unit](v)

    def to(self: Self, value: Distance) -> str:
        return str(value)

    def validate(self: Self, value: Any) -> None:
        try:
            assert isinstance(value, str)
            self.parser.parse(value)
        except AssertionError, ValueError, ParseError:
            raise ValueError(f"Invalid distance {value}")


class DIPSwitchMapper(Mapper[list[str], DIPSwitches]):
    """
    Map between lists of activated DIP switches and DIPSwitches.
    """

    def from_(self: Self, value: list[str] | None) -> DIPSwitches:
        if value is None:
            return DIPSwitches.defaults()

        return DIPSwitches({DIPSwitch(key) for key in value})

    def to(self: Self, value: DIPSwitches) -> list[str]:
        return sorted([switch.value for switch in value.switches])

    def validate(self: Self, value: Any) -> None:
        if value is None:
            return

        if not is_str_list(value):
            raise ValueError("Must be a list of DIP switches")

        unexpected: list[str] = []

        for name in value:
            if name not in DIPSwitch:
                unexpected.append(name)

        if unexpected:
            message = "Unexpected dip switches: " + ", ".join(unexpected)

            raise ValueError(message)


class PrintCommandsMapper(Mapper[list[str], PrintCommands]):
    """
    Map between a list of print commands and PrintCommands enum cases.
    """

    def from_(self: Self, value: list[str] | None) -> PrintCommands | None:
        if value is None:
            return None
        return PrintCommands.from_labels(value)

    def to(self: Self, value: PrintCommands) -> list[str]:
        return value.labels

    def validate(self: Self, value: Any) -> None:
        if value is None:
            return

        if not is_str_list(value):
            raise ValueError("Must be a list of print commands")

        PrintCommands.from_labels(value)


class TabStopsMapper(Mapper[list[str], list[Distance]]):
    """
    Map between a list of string distances and a list of Ditsance tab stops.
    """

    _mapper = DistanceMapper()

    def from_(self: Self, value: list[str] | None) -> list[Distance] | None:
        if value is None:
            return None

        result = [self._mapper.from_(v) for v in value]

        if not all(r is not None for r in result):
            raise ValueError("Invalid distance None")

        return [r for r in result if r is not None]

    def to(self: Self, value: list[Distance]) -> list[str]:
        return [str(v) for v in value]

    def validate(self: Self, value: Any) -> None:
        if not is_str_list(value):
            raise ValueError("Must be a list of distances")
        for v in value:
            self._mapper.validate(v)


class LineSpacingMapper(Mapper[dict[str, Any], LineSpacing]):
    _mapper = DistanceMapper()

    def from_(self: Self, value: dict[str, Any] | None) -> LineSpacing | None:
        kwargs = self._kwargs(value)
        return LineSpacing(**kwargs)

    def to(self: Self, value: LineSpacing) -> dict[str, Any]:
        if value.kind == LineSpacingKind.LINES_PER_INCH:
            return {"lines_per_inch": value.lines_per_inch}
        return {"distance_between_lines": value.distance_between_lines}

    def validate(self: Self, value: Any) -> None:
        self._kwargs(value)

    def _kwargs(self: Self, value: dict[str, Any] | None) -> dict[str, Any]:
        if value is None:
            return {}

        assert isinstance(value, dict)

        extra: dict[str, Any] = dict(value)
        result: dict[str, Any] = {}

        if "distance_between_lines" in extra:
            distance_between_lines = extra.pop("distance_between_lines")

            self._mapper.validate(distance_between_lines)

            result["distance_between_lines"] = self._mapper.from_(
                distance_between_lines
            )

        if "lines_per_inch" in extra:
            lines_per_inch = extra.pop("lines_per_inch")
            if is_lines_per_inch(lines_per_inch):
                result["lines_per_inch"] = lines_per_inch
            else:
                raise ValueError("lines_per_inch must be 6 or 8")

        if extra:
            raise ValueError(f"Unknown arguments: {', '.join(extra.keys())}")

        return result


class QualityMapper(Mapper[str, Quality]):
    """
    Map between quality labels and Quality enum cases.
    """

    def from_(self: Self, value: str | None) -> Quality | None:
        if value is None:
            return None
        return Quality.from_label(value)

    def to(self: Self, value: Quality) -> str:
        return value.label

    def validate(self: Self, value: Any) -> None:
        if value is None:
            return
        try:
            Quality.from_label(value)
        except KeyError:
            raise ValueError(f"Unexpected value: {value}")
