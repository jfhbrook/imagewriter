from typing import Self

from imagewriter.client import Client
from imagewriter.widgets.toolkit import EnabledWidget


class PaperOutSensorWidget(EnabledWidget):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.paper_out_sensor is not None

        super().__init__(
            value=client.config.paper_out_sensor, description="Paper Out Sensor:"
        )

    def on_change(self: Self, value: bool) -> None:
        self.client.update_config(paper_out_sensor=value)
