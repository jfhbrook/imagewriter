from typing import Self

from imagewriter.client import Client
from imagewriter.widgets.toolkit import EnabledWidget


class SoftwareSelectResponseWidget(EnabledWidget):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        super().__init__(description="Sofware Select Response:")

        self.enabled = settings.software_select_response
