from imagewriter.base.quality import Quality
from imagewriter.client import Client
from imagewriter.widgets.config.quality import QualityWidget


def test_quality(client: Client) -> None:
    widget = QualityWidget(client)

    assert client.config.quality == Quality.NEAR_LETTER_QUALITY
    assert widget.setting == Quality.NEAR_LETTER_QUALITY
    assert widget.widget.value == "NLQ"

    widget.setting = Quality.DRAFT
    assert client.config.quality == Quality.DRAFT
    assert widget.setting == Quality.DRAFT
    assert widget.widget.value == "Draft"
