from typing import Any, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.character import Language
from imagewriter.client import Client
from imagewriter.widgets.toolkit import EnabledWidget, Label


class LanguageWidget(widgets.HBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        assert client.config.language is not None

        self.widget = widgets.Dropdown(
            options=[language.value for language in Language],
            value=self._selector(client.config.language),
            disabled=False,
        )

        self.widget.observe(self._on_select, names="value")

        super().__init__([Label("Language:"), self.widget])

    def _selector(self: Self, value: Language) -> str:
        return value.value

    def _value(self: Self, value: str) -> Language:
        return Language(value)

    def _on_select(self: Self, change: dict[str, Any]) -> None:
        self.client.update_config(language=self._value(change["new"]))

    @property
    def setting(self: Self) -> Language:
        value: str = self.widget.value if self.widget.value else "American"
        return self._value(value)

    @setting.setter
    def setting(self: Self, language: Language) -> None:
        self.widget.value = language.value


class EmojiCodesWidget(EnabledWidget):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        super().__init__(
            value=self.client.config.emoji_codes, description="Emoji Codes:"
        )

    def on_change(self: Self, value: bool) -> None:
        self.client.update_config(emoji_codes=value)
