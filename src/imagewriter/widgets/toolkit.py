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
        self._widget = widgets.Dropdown(
            **dict(
                kwargs,
                description="",
                options=[
                    self.YES,
                    self.NO,
                ],
                value=self.YES,
                disabled=False,
                layout=widgets.Layout(width="100px"),
            )
        )

        super().__init__([Label(description), self._widget])

    @property
    def yes_no(self: Self) -> bool:
        return self._widget.value == self.YES

    @yes_no.setter
    def yes_no(self: Self, value: bool) -> None:
        self._widget.value = self.YES if value else self.NO


class EnabledWidget(widgets.HBox):
    ENABLED = "Enabled"
    DISABLED = "Disabled"

    def __init__(self: Self, **kwargs: Any) -> None:
        description = kwargs.get("description")
        self._widget = widgets.Dropdown(
            **dict(
                kwargs,
                description="",
                options=[
                    self.ENABLED,
                    self.DISABLED,
                ],
                value=self.ENABLED,
                disabled=False,
            )
        )

        super().__init__([Label(description), self._widget])

    @property
    def enabled(self: Self) -> bool:
        return self.value == self.ENABLED

    @enabled.setter
    def enabled(self: Self, value: bool) -> None:
        self.value = self.ENABLED if value else self.DISABLED
