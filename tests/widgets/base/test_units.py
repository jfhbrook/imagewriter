from unittest.mock import Mock

import pytest

from imagewriter.base.units import Centimeter, Inch
from imagewriter.widgets.base.units import DistanceWidget


@pytest.fixture
def on_change() -> Mock:
    return Mock()


@pytest.fixture
def distance(on_change: Mock) -> DistanceWidget:
    distance = DistanceWidget(Inch(5), min=Inch(0), max=Inch(10), step=Inch(0.1))

    distance.on_change = on_change

    return distance


def test_distance_init(distance: DistanceWidget) -> None:
    assert distance.distance == Inch(5)
    assert distance.value_.value == 5
    assert distance.cls.cls == Inch


def test_distance_distance(distance: DistanceWidget, on_change: Mock) -> None:
    distance.distance = Centimeter(2)

    assert distance.distance == Centimeter(2)
    assert distance.value_.value == 2
    assert distance.cls.cls == Centimeter

    on_change.assert_called_once_with(Centimeter(2))


def test_distance_value(distance: DistanceWidget, on_change: Mock) -> None:
    distance.value_.value = 2

    assert distance.distance == Inch(2)
    assert distance.cls.cls == Inch

    on_change.assert_called_once_with(Inch(2))


def test_distance_cls(distance: DistanceWidget, on_change: Mock) -> None:
    distance.distance = Inch(1)

    on_change.reset_mock()

    distance.cls.cls = Centimeter
    distance.value_.cls = Centimeter

    assert distance.distance == Centimeter(2.54)
    assert distance.value_.value == 2.54
    assert distance.cls.cls == Centimeter

    on_change.assert_called_once_with(Centimeter(2.54))
