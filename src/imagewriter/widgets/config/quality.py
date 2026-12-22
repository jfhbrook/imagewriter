from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.quality import Quality
from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label

# TODO: Leverage lookups in base quality
QUALITIES: dict[str, Quality] = {
    "Correspondence": Quality.CORRESPONDENCE,
    "Draft": Quality.DRAFT,
    "NLQ": Quality.NEAR_LETTER_QUALITY,
}

QUALITY_NAMES: dict[Quality, str] = {
    quality: name for name, quality in QUALITIES.items()
}


class QualityWidget(widgets.HBox):
    DEFAULT = "Draft"

    def __init__(self: Self, client: Client) -> None:
        self._widget = widgets.Dropdown(
            options=list(QUALITIES.keys()),
            value=QUALITY_NAMES[client.settings.quality],
            disabled=False,
            layout=widgets.Layout(width="100px"),
        )

        super().__init__([Label("Quality:"), self._widget])

    @property
    def quality(self: Self) -> Quality:
        value: str = self._widget.value if self._widget.value else self.DEFAULT
        return QUALITIES[value]

    @quality.setter
    def quality(self: Self, quality: Quality) -> None:
        self._widget.value = QUALITY_NAMES[quality]
