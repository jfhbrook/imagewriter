from typing import Any, Protocol, Self

import ipywidgets as widgets  # type: ignore


class Label(widgets.Label):
    def __init__(self: Self, value: Any, **kwargs: Any) -> None:
        kwargs["layout"] = widgets.Layout(
            width="180px", display="flex", justify_content="flex-end"
        )

        super().__init__(value, **kwargs)


def header(value: str, level: int = 4) -> widgets.Widget:
    if level >= 4:
        return widgets.Label(value=value, style={"font_weight": "bold"})
    return widgets.HTML(value=f"<h{level}>{value}</h{level}>")


class BoolCallback(Protocol):
    def __call__(self: Self, value: bool) -> None: ...


class YesNoWidget(widgets.HBox):
    YES = "Yes"
    NO = "No"

    def __init__(self: Self, **kwargs: Any) -> None:
        description = kwargs.get("description")
        value = kwargs.get("value")

        self.widget = widgets.Dropdown(
            **dict(
                kwargs,
                description="",
                options=[
                    self.YES,
                    self.NO,
                ],
                value=self._selector(value),
                disabled=False,
                layout=widgets.Layout(width="100px"),
            )
        )

        def default_on_change(value: bool) -> None:
            pass

        self.on_change: BoolCallback = default_on_change
        self.widget.observe(self._on_change, names="value")

        super().__init__([Label(description), self.widget])

    def _selector(self: Self, value: Any) -> str:
        return self.YES if value else self.NO

    def _value(self: Self, value: Any) -> bool:
        return value == self.YES

    def _on_change(self: Self, changes: dict[str, Any]) -> None:
        assert self.widget.value is not None

        self.on_change(self._value(self.widget.value))

    @property
    def yes_no(self: Self) -> bool:
        return self.widget.value == self.YES

    @yes_no.setter
    def yes_no(self: Self, value: bool) -> None:
        self.widget.value = self._selector(value)


class EnabledWidget(widgets.HBox):
    ENABLED = "Enabled"
    DISABLED = "Disabled"

    def __init__(self: Self, **kwargs: Any) -> None:
        description = kwargs.get("description")
        value = kwargs.get("value")

        self.widget = widgets.Dropdown(
            **dict(
                kwargs,
                description="",
                options=[
                    self.ENABLED,
                    self.DISABLED,
                ],
                value=self._selector(value),
                disabled=False,
            )
        )

        def default_on_change(value: bool) -> None:
            pass

        self.on_change: BoolCallback = default_on_change
        self.widget.observe(self._on_change, names="value")

        super().__init__([Label(description), self.widget])

    def _selector(self: Self, value: Any) -> str:
        return self.ENABLED if value else self.DISABLED

    def _value(self: Self, value: Any) -> bool:
        return value == self.ENABLED

    def _on_change(self: Self, changes: dict[str, Any]) -> None:
        assert self.widget.value is not None

        self.on_change(self._value(self.widget.value))

    @property
    def enabled(self: Self) -> bool:
        return self._value(self.widget.value)

    @enabled.setter
    def enabled(self: Self, value: bool) -> None:
        self.widget.value = self._selector(value)
