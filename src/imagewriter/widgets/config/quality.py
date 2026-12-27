from typing import Any, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.quality import Quality
from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label


class QualityWidget(widgets.HBox):
    DEFAULT = "Draft"

    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.quality is not None

        self.widget = widgets.Dropdown(
            options=[quality.label for quality in Quality],
            value=self._selector(client.config.quality),
            disabled=False,
            layout=widgets.Layout(width="100px"),
        )

        self.widget.observe(self._on_select, names="value")

        super().__init__([Label("Quality:"), self.widget])

    def _selector(self: Self, value: Quality) -> str:
        return value.label

    def _value(self: Self, value: str) -> Quality:
        return Quality.from_label(value)

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        self.client.update_config(quality=self._value(change["new"]))

    @property
    def setting(self: Self) -> Quality:
        assert self.widget.value is not None
        return self._value(self.widget.value)

    @setting.setter
    def setting(self: Self, value: Quality) -> None:
        self.widget.value = self._selector(value)
