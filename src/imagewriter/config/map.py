from typing import Any, Protocol, Self

from parsy import ParseError, alt, regex, seq, string, whitespace  # type: ignore

from imagewriter.base.character import Language
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.switch import DIPSwitch, DIPSwitches
from imagewriter.base.units import Centimeter, Distance, Inch, Millimeter, Pica, Point


class Mapper[F, T](Protocol):
    def from_(self: Self, value: F | None) -> T | None: ...

    def to(self: Self, value: T) -> F: ...

    def validate(self: Self, value: F) -> None: ...


class PitchMapper(Mapper[str, Pitch]):
    def from_(self: Self, value: str | None) -> Pitch | None:
        if value is None:
            return None
        return Pitch(value)

    def to(self: Self, value: Pitch) -> str:
        return value.value

    def validate(self: Self, value: str | None) -> None:
        if value is None:
            return
        try:
            Pitch(value)
        except ValueError:
            raise ValueError(f"Unexpected value: {value}")


class QualityMapper(Mapper[str, Quality]):
    def from_(self: Self, value: str | None) -> Quality | None:
        if value is None:
            return None
        return Quality.from_label(value)

    def to(self: Self, value: Quality) -> str:
        return value.label

    def validate(self: Self, value: str | None) -> None:
        if value is None:
            return
        try:
            Quality.from_label(value)
        except KeyError:
            raise ValueError(f"Unexpected value: {value}")


class LanguageMapper(Mapper[str, Language]):
    def from_(self: Self, value: str | None) -> Language | None:
        if value is None:
            return None
        return Language(value)

    def to(self: Self, value: Language) -> str:
        return value.value

    def validate(self: Self, value: str | None) -> None:
        if value is None:
            return
        try:
            Language(value)
        except ValueError:
            raise ValueError(f"Unexpected value: {value}")


class PrintCommandsMapper(Mapper[list[str], PrintCommands]):
    def from_(self: Self, value: list[str] | None) -> PrintCommands | None:
        if value is None:
            return None
        return PrintCommands.from_labels(value)

    def to(self: Self, value: PrintCommands) -> list[str]:
        return value.labels

    def validate(self: Self, value: list[str] | None) -> None:
        if value is None:
            return

        PrintCommands.from_labels(value)


class DIPSwitchMapper(Mapper[list[str], DIPSwitches]):
    def from_(self: Self, value: list[str] | None) -> DIPSwitches:
        if value is None:
            return DIPSwitches.defaults()

        return DIPSwitches({DIPSwitch(key) for key in value})

    def to(self: Self, value: DIPSwitches) -> list[str]:
        return sorted([switch.value for switch in value.switches])

    def validate(self: Self, value: Any) -> None:
        if value is None:
            return

        if not isinstance(value, list):
            raise ValueError("Must be a list of strings")  # noqa

        unexpected: list[str] = []

        for name in value:
            if name not in DIPSwitch:
                unexpected.append(name)

        if unexpected:
            message = "Unexpected dip switches: " + ", ".join(unexpected)

            raise ValueError(message)


UNITS_MAP: dict[str, Any] = {
    "in": Inch,
    "cm": Centimeter,
    "mm": Millimeter,
    "pt": Point,
    "p": Pica,
}


class DistanceMapper(Mapper[str, Distance]):
    parser = seq(
        regex(r"[0-9][0-9]*(\.[0-9])?").map(float) << whitespace,
        alt(*[string(name) for name in UNITS_MAP]),
    )

    def from_(self: Self, value: str | None) -> Distance | None:
        if value is None:
            return None
        v, unit = self.parser.parse(value)

        return UNITS_MAP[unit](v)

    def to(self: Self, value: Distance) -> str:
        return str(value)

    def validate(self: Self, value: Any) -> None:
        try:
            self.parser.parse(value)
        except ValueError, ParseError:
            raise ValueError(f"Invalid distance {value}")


class TabStopsMapper(Mapper[list[str], list[Distance]]):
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
        if not isinstance(value, list):
            raise ValueError("Tab stops must be a list")  # noqa
        for v in value:
            self._mapper.validate(v)
