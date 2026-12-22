from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.print import PrintCommands
from imagewriter.client import Client
from imagewriter.widgets.toolkit import Label


class PrintCommandsWidget(widgets.HBox):
    CR_LF_AND_FF = "CR, LF and FF"
    CR_ONLY = "CR Only"

    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        self._widget = widgets.Dropdown(
            options=[self.CR_LF_AND_FF, self.CR_ONLY],
            disabled=False,
            layout=widgets.Layout(width="200px"),
        )

        super().__init__([Label("Print Commands:"), self._widget])

        self.print_commands = settings.print_commands

    @property
    def print_commands(self: Self) -> PrintCommands:
        return (
            PrintCommands.CR_LF_AND_FF
            if self._widget.value == self.CR_LF_AND_FF
            else PrintCommands.CR_ONLY
        )

    @print_commands.setter
    def print_commands(self: Self, print_commands: PrintCommands) -> None:
        self._widget.value = (
            self.CR_LF_AND_FF
            if print_commands == PrintCommands.CR_LF_AND_FF
            else self.CR_ONLY
        )
