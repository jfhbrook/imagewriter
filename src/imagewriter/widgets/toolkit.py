from typing import Any, Self

import ipywidgets as widgets  # type: ignore


class Label(widgets.Label):
    def __init__(self: Self, value: str, **kwargs: Any) -> None:
        kwargs["layout"] = widgets.Layout(width="150px")

        super().__init__(value, **kwargs)


def header(value: str, level: int = 4) -> widgets.HTML:
    return widgets.HTML(value=f"<h{level}>{value}</h{level}>")


class YesNoWidget(widgets.Dropdown):
    YES = "Yes"
    NO = "No"

    def __init__(self: Self, **kwargs: Any) -> None:
        super().__init__(
            **dict(
                kwargs,
                options=[
                    self.YES,
                    self.NO,
                ],
                value=self.YES,
                disabled=False,
            )
        )

    @property
    def yes_no(self: Self) -> bool:
        return self.value == self.YES

    @yes_no.setter
    def yes_no(self: Self, value: bool) -> None:
        self.value = self.YES if value else self.NO


class EnabledWidget(widgets.Dropdown):
    ENABLED = "Enabled"
    DISABLED = "Disabled"

    def __init__(self: Self, **kwargs: Any) -> None:
        super().__init__(
            **dict(
                kwargs,
                options=[
                    self.ENABLED,
                    self.DISABLED,
                ],
                value=self.ENABLED,
                disabled=False,
            )
        )

    @property
    def enabled(self: Self) -> bool:
        return self.value == self.ENABLED

    @enabled.setter
    def enabled(self: Self, value: bool) -> None:
        self.value = self.ENABLED if value else self.DISABLED
