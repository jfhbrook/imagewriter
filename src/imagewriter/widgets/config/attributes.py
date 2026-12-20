from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client


class SlashedZeroWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings
        value = "Slashed" if settings.slashed_zero else "Unslashed"

        super().__init__(
            options=["Slashed", "Unslashed"],
            value=value,
            description="Zero:",
        )

    @property
    def slashed_zero(self: Self) -> bool:
        return self.value == "Slashed"

    @slashed_zero.setter
    def slashed_zero(self: Self, slashed_zero: bool) -> None:
        self.value = "Slashed" if slashed_zero else "Unslashed"
