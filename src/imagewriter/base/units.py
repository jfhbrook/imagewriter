"""
Various distance/length units supported by the ImageWriter II, and conversions
between them.

Attributes:
    VERTICAL_RESOLUTION: The vertical resolution of the ImageWriter II (1/144 in)
    Length: A `Distance` or an `int`. For commands that take a Length, integer values
        are passed directly, while `Distance` values are converted to the appropriate
        integer value.
"""

from abc import ABC, abstractmethod
from typing import Protocol, Self, TypeVar

from imagewriter.base.pitch import Pitch

VERTICAL_RESOLUTION = 144  # Per inch

D = TypeVar("D", bound="Distance")


class Unit(Protocol):
    @property
    def inches(self: Self) -> float: ...

    @property
    def centimeters(self: Self) -> float: ...

    @property
    def millimeters(self: Self) -> float: ...

    @property
    def points(self: Self) -> float: ...

    @property
    def picas(self: Self) -> float: ...

    @property
    def vertical(self: Self) -> int: ...


class Distance(ABC):
    """
    A base class for distances - a value in some unit.
    """

    def __init__(self: Self, value: float) -> None:
        self.value: float = float(value)

    @property
    @abstractmethod
    def name(self: Self) -> str:
        raise NotImplementedError("name")

    @property
    @abstractmethod
    def inches(self: Self) -> float:
        """
        The distance in inches.
        """

        raise NotImplementedError("inches")

    @property
    def centimeters(self: Self) -> float:
        """
        The distance in centimeters.
        """

        return self.inches * 2.54

    @property
    def millimeters(self: Self) -> float:
        """
        The distance in millimeters.
        """

        return self.centimeters * 10

    @property
    def points(self: Self) -> float:
        """
        The distance in points.
        """

        return self.inches * 72

    @property
    def picas(self: Self) -> float:
        """
        The distance in picas.
        """

        return self.inches * 6

    @property
    def vertical(self: Self) -> int:
        """
        The distance in vertical units of 144 units per inch.
        """

        return int(self.inches * VERTICAL_RESOLUTION)

    @classmethod
    def from_(cls: type[Self], from_: Distance | PitchUnit) -> Self:
        """
        Convert a given distance or pitch unit into this class.
        """

        if isinstance(from_, PitchUnit):
            return cls._from(from_.into(Inch))

        return cls._from(from_)

    @classmethod
    def _from(cls: type[Self], from_: Distance) -> Self:
        """
        Convert a given distance into this class.
        """
        raise NotImplementedError("from")

    def into(self: Self, cls: type[D]) -> D:
        """
        Convert this distance into a distance of the given class.
        """

        return cls.from_(self)

    def __eq__(self: Self, other: object) -> bool:
        if isinstance(other, (Distance, PitchUnit)):
            _other = other.into(self.__class__)
        else:
            return False

        return str(_other) == str(self)

    def __lt__(self: Self, other: object) -> bool:
        if isinstance(other, (Distance, PitchUnit)):
            _other = other.into(self.__class__)
        else:
            return NotImplemented

        return self.inches < _other.inches

    def __mul__(self: Self, other: object) -> Self:
        if isinstance(other, (int, float)):
            return self.__class__(self.value * other)

        return NotImplemented

    def __rmul__(self: Self, other: object) -> Self:
        return self.__mul__(other)

    def __truediv__(self: Self, other: object) -> Self:
        if isinstance(other, (int, float)):
            return self.__class__(self.value / other)

        return NotImplemented

    def __floordiv__(self: Self, other: object) -> Self:
        if isinstance(other, (int, float)):
            return self.__class__(self.value // other)

        return NotImplemented

    def __str__(self: Self) -> str:
        if int(self.value) == self.value:
            return f"{int(self.value)} {self.name}"

        value = f"{self.value:.3f}".rstrip("0")
        return f"{value} {self.name}"

    def __repr__(self: Self) -> str:
        return f"{self.__class__.__name__}({self.value})"


class Inch(Distance):
    """
    A distance in inches.
    """

    @property
    def name(self: Self) -> str:
        return "in"

    @property
    def inches(self: Self) -> float:
        return self.value

    @classmethod
    def _from(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.inches)


class Centimeter(Distance):
    """
    A distance in centimeters.
    """

    @property
    def name(self: Self) -> str:
        return "cm"

    @property
    def inches(self: Self) -> float:
        return self.value / 2.54

    @property
    def centimeters(self: Self) -> float:
        return self.value

    @classmethod
    def _from(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.centimeters)


class Millimeter(Distance):
    """
    A distance in millimeters.
    """

    @property
    def name(self: Self) -> str:
        return "mm"

    @property
    def inches(self: Self) -> float:
        return self.value / 25.4

    @property
    def centimeters(self: Self) -> float:
        return self.value / 10

    @property
    def millimeters(self: Self) -> float:
        return self.value

    @classmethod
    def _from(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.millimeters)


class Point(Distance):
    """
    A distance in points, as commonly used for font sizes. There are 72 points to an
    inch.
    """

    @property
    def name(self: Self) -> str:
        return "pt"

    @property
    def inches(self: Self) -> float:
        return self.value / 72

    @property
    def points(self: Self) -> float:
        return self.value

    @classmethod
    def _from(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.points)


class Pica(Distance):
    """
    A distance in picas, as commonly used in page layouts. There are 6 picas to an
    inch.
    """

    @property
    def name(self: Self) -> str:
        return "p"

    @property
    def inches(self: Self) -> float:
        return self.value / 6

    @property
    def picas(self: Self) -> float:
        return self.value

    @classmethod
    def _from(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.picas)


class Vertical(Distance):
    """
    A distance in increments of vertical resolution at 144 dots per inch.
    """

    @property
    def name(self: Self) -> str:
        return "vertical"

    @property
    def inches(self: Self) -> float:
        return self.value / VERTICAL_RESOLUTION

    @property
    def vertical(self: Self) -> int:
        return int(self.value)

    @classmethod
    def _from(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.vertical)


class PitchUnit(ABC):
    """
    A base class for units depending on a pitch.
    """

    def __init__(self: Self, value: float, pitch: Pitch) -> None:
        self.value = int(value)
        self.pitch = pitch

    @property
    @abstractmethod
    def name(self: Self) -> str:
        raise NotImplementedError("name")

    @property
    def inches(self: Self) -> float:
        return self.into(Inch).value

    @property
    def centimeters(self: Self) -> float:
        return self.into(Centimeter).value

    @property
    def millimeters(self: Self) -> float:
        return self.into(Centimeter).value

    @property
    def points(self: Self) -> float:
        return self.into(Centimeter).value

    @property
    def picas(self: Self) -> float:
        return self.into(Pica).value

    @property
    def vertical(self: Self) -> int:
        return self.into(Vertical).vertical

    @classmethod
    def from_(cls: type[Self], from_: Distance | PitchUnit, pitch: Pitch) -> Self:
        distance = from_.into(Inch)
        return cls._from(distance, pitch)

    @classmethod
    def _from(cls: type[Self], from_: Distance, pitch: Pitch) -> Self:
        raise NotImplementedError("from_")

    @abstractmethod
    def into(self: Self, cls: type[Distance]) -> Distance:
        """
        Convert a pitch unit into a distance.
        """

        raise NotImplementedError("into")

    def at(self: Self, pitch: Pitch) -> Self:
        """
        The equivalent units at a different pitch.
        """

        distance = self.into(Inch)

        return self.__class__.from_(distance, pitch)

    def __eq__(self: Self, other: object) -> bool:
        if isinstance(other, PitchUnit):
            return self.value == other.at(self.pitch).value

        if isinstance(other, Distance):
            return other == self.into(other.__class__)

        return NotImplemented

    def __lt__(self: Self, other: object) -> bool:
        if isinstance(other, PitchUnit):
            return self.value < other.at(self.pitch).value

        if isinstance(other, Distance):
            return other < self.into(other.__class__)

        return NotImplemented

    def __mul__(self: Self, other: object) -> Self:
        if isinstance(other, (int, float)):
            return self.__class__(self.value * other, self.pitch)

        return NotImplemented

    def __rmul__(self: Self, other: object) -> Self:
        return self.__mul__(other)

    def __truediv__(self: Self, other: object) -> Self:
        if isinstance(other, (int, float)):
            return self.__class__(self.value / other, self.pitch)

        return NotImplemented

    def __floordiv__(self: Self, other: object) -> Self:
        if isinstance(other, (int, float)):
            return self.__class__(self.value // other, self.pitch)

        return NotImplemented

    def __str__(self: Self) -> str:
        return f"{self.value} {self.name}"

    def __repr__(self: Self) -> str:
        return f"{self.__class__.__name__}({self.value}, pitch={self.pitch})"


class HorizontalDPI(PitchUnit):
    """
    Increments of horizontal graphics resolution at the given pitch.
    """

    @property
    def name(self: Self) -> str:
        return "horizontal dots"

    @classmethod
    def _from(cls: type[Self], from_: Distance, pitch: Pitch) -> Self:
        dpi = int(from_.inches * pitch.horizontal_resolution)

        return cls(dpi, pitch)

    def into(self: Self, cls: type[Distance]) -> Distance:
        inches = self.value / self.pitch.horizontal_resolution
        return Inch(inches).into(cls)


class CharacterCount(PitchUnit):
    """
    A character count at the given pitch.
    """

    @property
    def name(self: Self) -> str:
        return "characters"

    @classmethod
    def _from(cls: type[Self], from_: Distance, pitch: Pitch) -> Self:
        cpi = from_.inches * pitch.characters_per_inch

        return cls(cpi, pitch)

    def into(self: Self, cls: type[Distance]) -> Distance:
        inches = self.value / self.pitch.characters_per_inch
        return Inch(inches).into(cls)


Length = Distance | PitchUnit


LINE_WIDTH = Inch(8)
