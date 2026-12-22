from typing import Self

from imagewriter.client import Client
from imagewriter.widgets.toolkit import EnabledWidget


class PaperOutSensorWidget(EnabledWidget):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        super().__init__(description="Paper Out Sensor:")

        self.enabled = settings.paper_out_sensor
