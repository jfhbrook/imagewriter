from typing import Any, Self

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

        def on_change(changes: dict[str, Any]) -> None:
            self.on_change(self._value(changes["new"]))

        self.widget.observe(on_change, names="value")

        super().__init__([Label(description), self.widget])

    def _selector(self: Self, value: Any) -> str:
        return self.YES if value else self.NO

    def _value(self: Self, value: Any) -> bool:
        return value == self.YES

    def on_change(self: Self, value: bool) -> None:
        pass

    @property
    def setting(self: Self) -> bool:
        return self.widget.value == self.YES

    @setting.setter
    def setting(self: Self, value: bool) -> None:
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

        def on_change(changes: dict[str, Any]) -> None:
            self.on_change(self._value(changes["new"]))

        self.widget.observe(on_change, names="value")

        super().__init__([Label(description), self.widget])

    def _selector(self: Self, value: Any) -> str:
        return self.ENABLED if value else self.DISABLED

    def _value(self: Self, value: Any) -> bool:
        return value == self.ENABLED

    def on_change(self: Self, value: bool) -> None:
        pass

    @property
    def setting(self: Self) -> bool:
        return self._value(self.widget.value)

    @setting.setter
    def setting(self: Self, value: bool) -> None:
        self.widget.value = self._selector(value)
