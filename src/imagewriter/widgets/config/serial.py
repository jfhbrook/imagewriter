from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client


class IncludeEighthDataBitWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Included" if settings.include_eighth_data_bit else "Ignored"

        super().__init__(
            options=["Ignored", "Included"],
            value=value,
            description="8th bit:",
        )

    @property
    def include_eighth_data_bit(self: Self) -> bool:
        return self.value == "Included"

    @include_eighth_data_bit.setter
    def include_eighth_data_bit(self: Self, include_eighth_data_bit: bool) -> None:
        self.value = "Included" if include_eighth_data_bit else "Ignored"
