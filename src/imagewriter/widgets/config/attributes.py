from typing import Any, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label


class SlashedZeroWidget(widgets.HBox):
    SLASHED = "Slashed"
    UNSLASHED = "Unslashed"

    def __init__(self: Self, client: Client) -> None:
        self.client = client

        self.widget = widgets.Dropdown(
            options=[self.SLASHED, self.UNSLASHED],
            value=self._selector(client.config.slashed_zero),
            layout=widgets.Layout(width="100px"),
        )

        super().__init__([Label("Zero:"), self.widget])

        self.widget.observe(self._on_select, names="value")

    @classmethod
    def _selector(cls: type[Self], value: bool) -> str:
        if value:
            return cls.SLASHED
        return cls.UNSLASHED

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        value = change["new"] == self.SLASHED

        self.client.update_config(slashed_zero=value)

    @property
    def setting(self: Self) -> bool:
        return self.widget.value == self.SLASHED

    @setting.setter
    def setting(self: Self, value: bool) -> None:
        if value:
            self.widget.value = self.SLASHED
        else:
            self.widget.value = self.UNSLASHED
