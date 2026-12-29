from typing import Any, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.pitch import Pitch
from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label


class PitchWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        value = client.config.pitch
        assert value is not None

        self.widget = widgets.Dropdown(
            options=[pitch.value for pitch in Pitch],
            value=self._selector(value),
            disabled=False,
            layout=widgets.Layout(width="100px"),
        )

        self.widget.observe(self._on_select, names="value")

        super().__init__([Label("Pitch:"), self.widget])

    def _selector(self: Self, value: Pitch) -> str:
        return value.value

    def _value(self: Self, value: str) -> Pitch:
        return Pitch(value)

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        self.client.update_config(pitch=self._value(change["new"]))

    @property
    def setting(self: Self) -> Pitch:
        assert self.widget.value is not None
        return self._value(self.widget.value)

    @setting.setter
    def setting(self: Self, value: Pitch) -> None:
        self.widget.value = self._selector(value)
