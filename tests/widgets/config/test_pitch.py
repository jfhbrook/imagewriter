from imagewriter.base.pitch import Pitch
from imagewriter.client import Client
from imagewriter.widgets.config.pitch import PitchWidget


def test_pitch(client: Client) -> None:
    widget = PitchWidget(client)

    assert client.config.pitch == Pitch.ELITE
    assert widget.setting == Pitch.ELITE
    assert widget.widget.value == "Elite"

    widget.setting = Pitch.CONDENSED
    assert client.config.pitch == Pitch.CONDENSED
    assert widget.setting == Pitch.CONDENSED
    assert widget.widget.value == "Condensed"
