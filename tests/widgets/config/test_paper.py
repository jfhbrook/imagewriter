from imagewriter.client import Client
from imagewriter.widgets.config.paper import PaperOutSensorWidget


def test_paper_out_sensor(client: Client) -> None:
    widget = PaperOutSensorWidget(client)

    assert client.config.paper_out_sensor
    assert widget.setting
    assert widget.widget.value == "Enabled"

    widget.setting = False

    assert not client.config.paper_out_sensor
    assert not widget.setting
    assert widget.widget.value == "Disabled"
