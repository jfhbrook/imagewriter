from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.character import Language
from imagewriter.client import Client
from imagewriter.widgets.toolkit import EnabledWidget, Label

LANGUAGES: dict[str, Language] = {language.value: language for language in Language}


class LanguageWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:

        self._widget = widgets.Dropdown(
            options=list(LANGUAGES.keys()),
            value=client.settings.language.value,
            disabled=False,
        )

        super().__init__([Label("Language:"), self._widget])

    @property
    def language(self: Self) -> Language:
        value: str = self._widget.value if self._widget.value else "American"
        return LANGUAGES[value]

    @language.setter
    def language(self: Self, language: Language) -> None:
        self._widget.value = language.value


class EmojiCodesWidget(EnabledWidget):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        super().__init__(description="Emoji Codes:")

        self.enabled = settings.emoji_codes
