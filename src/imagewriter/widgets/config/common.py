from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client
from imagewriter.widgets.config.attributes import SlashedZeroWidget
from imagewriter.widgets.config.boundaries import LeftMarginWidget, PageLengthWidget
from imagewriter.widgets.config.character import EmojiCodesWidget
from imagewriter.widgets.config.motion import (
    LineSpacingWidget,
    PerforationSkipWidget,
)
from imagewriter.widgets.config.pitch import PitchWidget
from imagewriter.widgets.config.quality import QualityWidget
from imagewriter.widgets.config.serial import PortWidget
from imagewriter.widgets.toolkit import Label


class ConnectionConfigWidget(widgets.VBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        self._port_widget = PortWidget(client)

        super().__init__([Label("Connection"), self._port_widget])


class LayoutConfigWidget(widgets.VBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        self._left_margin_widget = LeftMarginWidget(client)
        self._page_length_widget = PageLengthWidget(client)
        self._perforation_skip_widget = PerforationSkipWidget(client)
        # TODO: tab stops

        super().__init__(
            [
                Label("Layout"),
                widgets.HBox(
                    [
                        widgets.VBox(
                            [
                                widgets.Label("Left Margin:"),
                                widgets.Label("Page Length:"),
                                widgets.Label("Perf Skip:"),
                            ]
                        ),
                        widgets.VBox(
                            [
                                self._left_margin_widget,
                                self._page_length_widget,
                                self._perforation_skip_widget,
                            ]
                        ),
                    ]
                ),
            ]
        )


class FormattingConfigWidget(widgets.VBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        self._pitch_widget = PitchWidget(client)
        self._quality_widget = QualityWidget(client)

        self._line_spacing_widget = LineSpacingWidget(client)

        # self._line_spacing_widget.layout.width = "75%"
        self._slashed_zero_widget = SlashedZeroWidget(client)
        self._emoji_codes_widget = EmojiCodesWidget(client)

        super().__init__(
            [
                Label("Formatting"),
                widgets.VBox(
                    [
                        self._pitch_widget,
                        self._quality_widget,
                        self._slashed_zero_widget,
                        widgets.HBox(
                            [
                                widgets.Label("Line Spacing:"),
                                self._line_spacing_widget,
                            ]
                        ),
                    ]
                ),
            ]
        )


class CommonConfigWidget(widgets.VBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        self._connection_config_widget = ConnectionConfigWidget(client)
        self._layout_config_widget = LayoutConfigWidget(client)
        self._formatting_config_widget = FormattingConfigWidget(client)

        super().__init__(
            [
                self._connection_config_widget,
                self._layout_config_widget,
                self._formatting_config_widget,
            ]
        )
