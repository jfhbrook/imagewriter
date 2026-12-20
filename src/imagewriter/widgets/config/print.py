from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.print import PrintCommands
from imagewriter.client import Client


class PrintCommandsWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = (
            "CR, LF and FF"
            if settings.print_commands == PrintCommands.CR_LF_AND_FF
            else "CR only"
        )

        super().__init__(
            options=["CR, LF and FF", "CR only"],
            value=value,
            description="Print Cmds:",
            disabled=False,
        )

    @property
    def print_commands(self: Self) -> PrintCommands:
        return (
            PrintCommands.CR_LF_AND_FF
            if self.value == "CR, LF and FF"
            else PrintCommands.CR_ONLY
        )

    @print_commands.setter
    def print_commands(self: Self, print_commands: PrintCommands) -> None:
        self.value = (
            "CR, LF and FF"
            if print_commands == PrintCommands.CR_LF_AND_FF
            else "CR only"
        )
