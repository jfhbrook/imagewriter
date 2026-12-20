from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.pitch import Pitch
from imagewriter.client import Client

PITCHES: dict[str, Pitch] = {pitch.value: pitch for pitch in Pitch}


class PitchWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        super().__init__(
            options=list(PITCHES.keys()),
            value=client.settings.pitch.value,
            description="Pitch:",
            disabled=False,
        )

    @property
    def pitch(self: Self) -> Pitch:
        value: str = self.value if self.value else "Elite"
        return PITCHES[value]

    @pitch.setter
    def pitch(self: Self, pitch: Pitch) -> None:
        self.value = pitch.value
