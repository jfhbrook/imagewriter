from typing import Any, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.character import Language
from imagewriter.client import Client
from imagewriter.widgets.toolkit import EnabledWidget, Label

LANGUAGES: dict[str, Language] = {language.value: language for language in Language}


class LanguageWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        self.widget = widgets.Dropdown(
            options=list(LANGUAGES.keys()),
            value=client.settings.language.value,
            disabled=False,
        )

        self.widget.observe(self._on_select, names="value")

        super().__init__([Label("Language:"), self.widget])

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        self.client.update_config(language=self.setting)

    @property
    def setting(self: Self) -> Language:
        value: str = self.widget.value if self.widget.value else "American"
        return LANGUAGES[value]

    @setting.setter
    def setting(self: Self, language: Language) -> None:
        self.widget.value = language.value


class EmojiCodesWidget(EnabledWidget):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        super().__init__(
            value=self.client.config.emoji_codes, description="Emoji Codes:"
        )

        def on_change(value: bool) -> None:
            self.client.update_config(emoji_codes=value)

        self.on_change = on_change

    @property
    def setting(self: Self) -> bool:
        return self.enabled

    @setting.setter
    def setting(self: Self, value: bool) -> None:
        self.enabled = value
