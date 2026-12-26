from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.pitch import Pitch
from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label

PITCHES: dict[str, Pitch] = {pitch.value: pitch for pitch in Pitch}


class PitchWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        self._widget = widgets.Dropdown(
            options=list(PITCHES.keys()),
            value=client.settings.pitch.value,
            disabled=False,
            layout=widgets.Layout(width="100px"),
        )

        super().__init__([Label("Pitch:"), self._widget])

    @property
    def pitch(self: Self) -> Pitch:
        value: str = self._widget.value if self._widget.value else "Elite"
        return PITCHES[value]

    @pitch.setter
    def pitch(self: Self, pitch: Pitch) -> None:
        self._widget.value = pitch.value
