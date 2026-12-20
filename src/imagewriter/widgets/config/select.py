from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client


class SoftwareSelectResponseWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Enabled" if settings.software_select_response else "Disabled"

        super().__init__(
            options=[
                "Disabled",
                "Enabled",
            ],
            value=value,
            description="SW Select:",
            disabled=False,
        )

    @property
    def software_select_response(self: Self) -> bool:
        return self.value == "Enabled"

    @software_select_response.setter
    def software_select_response(self: Self, software_select_response: bool) -> None:
        self.value = "Enabled" if software_select_response else "Disabled"
