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
