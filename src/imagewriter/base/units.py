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
from collections.abc import Callable
from typing import Any, Literal, Self, TypeVar

from imagewriter.base.pitch import Pitch

VERTICAL_RESOLUTION = 144  # Per inch

D = TypeVar("D", bound="Distance")

UnitName = Literal["in", "cm", "mm", "pt", "p"]


class Distance(ABC):
    """
    A base class for distances - a value in some unit.
    """

    @property
    @abstractmethod
    def name(self: Self) -> UnitName:
        """
        The unit's name.
        """
        raise NotImplementedError("Distance.name")

    def __init__(self: Self, value: float) -> None:
        self.value: float = float(value)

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
    def from_vertical(cls: type[Self], vertical: int) -> Distance:
        """
        Convert from vertical increments to a unit.
        """

        return Inch(vertical / VERTICAL_RESOLUTION)

    def horizontal_dpi(self: Self, pitch: Pitch) -> int:
        """
        The distance in horizontal dots per inch, as in graphics mode, depending on pitch.
        """

        return int(self.inches * pitch.horizontal_resolution)

    def characters(self: Self, pitch: Pitch) -> int:
        """
        The distance in horizontal characters, depending on the pitch.
        """

        return int(self.inches * pitch.characters_per_inch)

    @classmethod
    def from_(cls: type[Self], from_: Distance) -> Self:
        """
        Convert a distance to this class.
        """

        raise NotImplementedError("Distance.from")

    def into(self: Self, cls: type[D]) -> D:
        """
        Convert this distance to another class.
        """

        return cls.from_(self)

    def __eq__(self: Self, other: object) -> bool:
        if not isinstance(other, Distance):
            raise ValueError("Can only compare to other Distances")  # noqa

        return str(self.__class__.from_(other)) == str(self)

    def __mul__(self: Self, other: Any) -> Self:
        if isinstance(other, (int, float)):
            return self.__class__(self.value * other)

        raise ValueError("Value must be an int or float")

    def __rmul__(self: Self, other: Any) -> Self:
        return self.__mul__(other)

    def __truediv__(self: Self, other: Any) -> Self:
        if isinstance(other, (int, float)):
            return self.__class__(self.value / other)

        raise ValueError("Value must be an int or float")

    def __floordiv__(self: Self, other: Any) -> Self:
        if isinstance(other, (int, float)):
            return self.__class__(self.value // other)

        raise ValueError("Value must be an int or float")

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
    def name(self: Self) -> UnitName:
        return "in"

    @property
    def inches(self: Self) -> float:
        return self.value

    @classmethod
    def from_(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.inches)


class Centimeter(Distance):
    """
    A distance in centimeters.
    """

    @property
    def name(self: Self) -> UnitName:
        return "cm"

    @property
    def inches(self: Self) -> float:
        return self.value / 2.54

    @property
    def centimeters(self: Self) -> float:
        return self.value

    @classmethod
    def from_(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.centimeters)


class Millimeter(Distance):
    """
    A distance in millimeters.
    """

    @property
    def name(self: Self) -> UnitName:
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
    def from_(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.millimeters)


class Point(Distance):
    """
    A distance in points, as commonly used for font sizes. There are 72 points to an
    inch.
    """

    @property
    def name(self: Self) -> UnitName:
        return "pt"

    @property
    def inches(self: Self) -> float:
        return self.value / 72

    @property
    def points(self: Self) -> float:
        return self.value

    @classmethod
    def from_(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.points)


class Pica(Distance):
    """
    A distince in picas, as commonly used in page layouts. There are 6 picas to an
    inch.
    """

    @property
    def name(self: Self) -> UnitName:
        return "p"

    @property
    def inches(self: Self) -> float:
        return self.value / 6

    @property
    def picas(self: Self) -> float:
        return self.value

    @classmethod
    def from_(cls: type[Self], from_: Distance) -> Self:
        return cls(from_.picas)


UNITS: dict[UnitName, type[Distance]] = {
    "in": Inch,
    "cm": Centimeter,
    "mm": Millimeter,
    "pt": Point,
    "p": Pica,
}

Length = Distance | int


def length_to_int(length: Length, get: Callable[[Distance], int | float]) -> int:
    """
    Convert a length to a raw int.
    """

    if isinstance(length, Distance):
        return int(get(length))
    return length


def length_to_distance(length: Length, convert: Callable[[int], Distance]) -> Distance:
    """
    Convert a length to an Distance.
    """

    if isinstance(length, Distance):
        return length
    return convert(length)
