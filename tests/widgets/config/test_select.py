from imagewriter.client import Client
from imagewriter.widgets.config.select import SoftwareSelectResponseWidget


def test_software_select_response(client: Client) -> None:
    widget = SoftwareSelectResponseWidget(client)

    assert not client.config.software_select_response
    assert not widget.setting
    assert widget.widget.value == "Disabled"

    widget.setting = True

    assert client.config.software_select_response
    assert widget.setting
    assert widget.widget.value == "Enabled"
