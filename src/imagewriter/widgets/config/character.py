from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.character import Language
from imagewriter.client import Client

LANGUAGES: dict[str, Language] = {language.value: language for language in Language}


class LanguageWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        super().__init__(
            options=list(LANGUAGES.keys()),
            value=client.settings.language.value,
            description="Language:",
            disabled=False,
        )

    @property
    def language(self: Self) -> Language:
        value: str = self.value if self.value else "American"
        return LANGUAGES[value]

    @language.setter
    def language(self: Self, language: Language) -> None:
        self.value = language.value


class EmojiCodesWidget(widgets.Dropdown):
    def __init__(self: Self, client: Client) -> None:
        settings = client.settings

        value = "Enabled" if settings.emoji_codes else "Disabled"

        super().__init__(
            options=[
                "Disabled",
                "Enabled",
            ],
            value=value,
            description="Emoji Codes:",
            disabled=False,
        )

    @property
    def emoji_codes(self: Self) -> bool:
        return self.value == "Enabled"

    @emoji_codes.setter
    def emoji_codes(self: Self, emoji_codes: bool) -> None:
        self.value = "Enabled" if emoji_codes else "Disabled"
