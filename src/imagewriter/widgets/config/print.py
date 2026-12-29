from typing import Any, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.print import PrintCommands
from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label


class PrintCommandsWidget(widgets.HBox):
    CR_LF_AND_FF = "CR, LF and FF"
    CR_ONLY = "CR Only"

    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.print_commands is not None

        self.widget = widgets.Dropdown(
            options=[self.CR_LF_AND_FF, self.CR_ONLY],
            value=self._selector(client.config.print_commands),
            disabled=False,
            layout=widgets.Layout(width="200px"),
        )

        self.widget.observe(self._on_select, names="value")

        super().__init__([Label("Print Commands:"), self.widget])

    def _selector(self: Self, value: PrintCommands) -> str:
        return (
            self.CR_LF_AND_FF if value == PrintCommands.CR_LF_AND_FF else self.CR_ONLY
        )

    def _value(self: Self, value: str) -> PrintCommands:
        return (
            PrintCommands.CR_LF_AND_FF
            if value == self.CR_LF_AND_FF
            else PrintCommands.CR_ONLY
        )

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        self.client.update_config(print_commands=self._value(change["new"]))

    @property
    def setting(self: Self) -> PrintCommands:
        assert self.widget.value is not None

        return self._value(self.widget.value)

    @setting.setter
    def setting(self: Self, value: PrintCommands) -> None:
        self.widget.value = self._selector(value)
