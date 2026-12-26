from imagewriter.client import Client
from imagewriter.widgets.config.attributes import SlashedZeroWidget


def test_slashed_zero(client: Client) -> None:
    widget = SlashedZeroWidget(client)

    assert not client.config.slashed_zero
    assert not widget.setting
    assert widget.widget.value == "Unslashed"

    widget.setting = True

    assert client.config.slashed_zero
    assert widget.setting
    assert widget.widget.value == "Slashed"

    widget.setting = False

    assert not client.config.slashed_zero
    assert not widget.setting
    assert widget.widget.value == "Unslashed"
