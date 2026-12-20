from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client


class PaperOutSensorWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Enabled" if settings.paper_out_sensor else "Disabled"

        super().__init__(
            options=[
                "Disabled",
                "Enabled",
            ],
            value=value,
            description="Paper Sensor:",
            disabled=False,
        )

    @property
    def paper_out_sensor(self: Self) -> bool:
        return self.value == "Enabled"

    @paper_out_sensor.setter
    def paper_out_sensor(self: Self, paper_out_sensor: bool) -> None:
        self.value = "Enabled" if paper_out_sensor else "Disabled"
