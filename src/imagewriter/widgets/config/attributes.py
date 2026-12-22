from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label


class SlashedZeroWidget(widgets.HBox):
    SLASHED = "Slashed"
    UNSLASHED = "UNSLASHED"

    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Slashed" if settings.slashed_zero else "Unslashed"

        self._widget = widgets.Dropdown(
            options=["Slashed", "Unslashed"],
            value=value,
            layout=widgets.Layout(width="100px"),
        )

        super().__init__([Label("Zero:"), self._widget])

    @property
    def slashed_zero(self: Self) -> bool:
        return self._widget.value == self.SLASHED

    @slashed_zero.setter
    def slashed_zero(self: Self, value: bool) -> None:
        self._widget.value = self.SLASHED if value else self.UNSLASHED
