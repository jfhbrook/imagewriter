from typing import Self

from imagewriter.client import Client
from imagewriter.widgets.toolkit import EnabledWidget


class SoftwareSelectResponseWidget(EnabledWidget):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.software_select_response is not None

        super().__init__(
            value=client.config.software_select_response,
            description="Sofware Select Response:",
        )

    def on_change(self: Self, value: bool) -> None:
        self.client.update_config(software_select_response=value)
