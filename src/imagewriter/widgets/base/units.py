from collections.abc import Generator
from contextlib import contextmanager
from typing import Any, Protocol, Self, cast

import ipywidgets as widgets  # type: ignore

from imagewriter.base.units import UNITS, Distance, UnitName

UNIT_NAMES: dict[type[Distance], UnitName] = {cls: name for name, cls in UNITS.items()}


class UnitClassWidget(widgets.Dropdown):
    def __init__(self: Self, distance: Distance) -> None:
        super().__init__(
            options=list(UNITS.keys()),
            value=UNIT_NAMES[distance.__class__],
            description="",
            disabled=False,
            layout=widgets.Layout(width="100px"),
        )

    @property
    def units(self: Self) -> UnitName:
        return cast(UnitName, self.value) if self.value else "in"

    @units.setter
    def units(self: Self, unit: UnitName) -> None:
        self.value = unit

    @property
    def cls(self: Self) -> type[Distance]:
        return UNITS[self.units]

    @cls.setter
    def cls(self: Self, cls: type[Distance]) -> None:
        self.value = UNIT_NAMES[cls]


class UnitValueWidget(widgets.BoundedFloatText):
    def __init__(
        self: Self, start: Distance, *, min: Distance, max: Distance, step: Distance
    ) -> None:
        self._cls = start.__class__
        self._min = self.cls.from_(min)
        self._max = self.cls.from_(max)
        self._step = self.cls.from_(step)

        super().__init__(
            value=start.value,
            min=self._min.value,
            max=self._max.value,
            step=self._step.value,
            description="",
            disabled=False,
            layout=widgets.Layout(width="100px"),
        )

    @property
    def cls(self: Self) -> type[Distance]:
        return self._cls

    @cls.setter
    def cls(self: Self, cls: type[Distance]) -> None:
        self._min = cls.from_(self._min)
        self._max = cls.from_(self._max)
        self._step = cls.from_(self._step)

        self.min = self._min.value
        self.max = self._max.value
        self.step = self._step.value

        self.value: float = self._cls(self.value).into(cls).value

        self._cls = cls

    @property
    def distance(self: Self) -> Distance:
        return self.cls(self.value)

    @distance.setter
    def distance(self: Self, distance: Distance) -> None:
        self.cls = distance.__class__
        self.value = distance.value
        self.min = self.cls.from_(self._min).value
        self.max = self.cls.from_(self._max).value
        self.step = self.cls.from_(self._step).value


class DistanceCallback(Protocol):
    def __call__(self: Self, value: Distance) -> None: ...


class DistanceWidget(widgets.HBox):
    """
    A widget for distances (in, cm, mm, pt, p).
    """

    def __init__(
        self: Self,
        start: Distance,
        *,
        min: Distance,
        max: Distance,
        step: Distance,
        layout: widgets.Layout | None = None,
    ) -> None:
        self.value_ = UnitValueWidget(start, min=min, max=max, step=step)
        self.cls = UnitClassWidget(start)

        def default_on_change(value: Distance) -> None:
            pass

        self.on_change: DistanceCallback = default_on_change
        self._muted = False

        self.value_.observe(lambda _: self._on_change(), names="value")
        self.cls.observe(self._on_cls_change, names="value")

        super().__init__([self.value_, self.cls])

        if layout is not None:
            self.layout = layout

    @contextmanager
    def _mute(self: Self) -> Generator[None]:
        prior = self._muted
        self._muted = True

        yield

        self._muted = prior

    def _on_cls_change(self: Self, change: dict[str, Any]) -> None:
        with self._mute():
            cls = self.cls.cls
            distance = self.value_.distance
            self.distance = distance.into(cls)
        self._on_change()

    def _on_change(self: Self) -> None:
        if not self._muted:
            self.on_change(self.distance)

    @property
    def distance(self: Self) -> Distance:
        return self.value_.distance

    @distance.setter
    def distance(self: Self, distance: Distance) -> None:
        with self._mute():
            self.value_.distance = distance
            self.cls.cls = distance.__class__
        self._on_change()
