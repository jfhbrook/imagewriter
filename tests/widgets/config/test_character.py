from imagewriter.base.character import Language
from imagewriter.client import Client
from imagewriter.widgets.config.character import EmojiCodesWidget, LanguageWidget


def test_language(client: Client) -> None:
    widget = LanguageWidget(client)

    assert client.config.language == Language.AMERICAN

    assert widget.widget.value == "American"

    widget.setting = Language.BRITISH

    assert client.config.language == Language.BRITISH
    assert widget.setting == Language.BRITISH


def test_emoji_codes(client: Client) -> None:
    widget = EmojiCodesWidget(client)

    assert client.config.emoji_codes
    assert widget.setting
    assert widget.widget.value == "Enabled"

    widget.setting = False

    assert not client.config.emoji_codes
    assert not widget.setting
    assert widget.widget.value == "Disabled"
