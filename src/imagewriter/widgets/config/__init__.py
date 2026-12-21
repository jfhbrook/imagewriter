from typing import Protocol, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.settings import Settings
from imagewriter.client import Client
from imagewriter.connection import Connection
from imagewriter.encoding.settings import apply_settings
from imagewriter.widgets.config.attributes import SlashedZeroWidget
from imagewriter.widgets.config.boundaries import LeftMarginWidget, PageLengthWidget
from imagewriter.widgets.config.character import EmojiCodesWidget, LanguageWidget
from imagewriter.widgets.config.motion import (
    AutoLFAfterCRWidget,
    CRInsertionWidget,
    LFWhenLineFullWidget,
    LineSpacingWidget,
    PerforationSkipWidget,
)
from imagewriter.widgets.config.paper import PaperOutSensorWidget
from imagewriter.widgets.config.path import ConfigPathWidget
from imagewriter.widgets.config.pitch import PitchWidget
from imagewriter.widgets.config.print import PrintCommandsWidget
from imagewriter.widgets.config.quality import QualityWidget
from imagewriter.widgets.config.select import SoftwareSelectResponseWidget
from imagewriter.widgets.config.serial import IncludeEighthDataBitWidget, PortWidget
from imagewriter.widgets.toolkit import Label


class ApplyButtonWidget(widgets.Button):
    def __init__(self: Self) -> None:
        super().__init__(
            description="Apply",
            disabled=False,
            button_style="",
            tooltip="Apply settings",
        )


class ApplyStatusWidget(widgets.Label):
    NOT_APPLIED = "❓ Not yet applied"
    APPLIED = "✅ Applied successfully"
    ERROR = "❌ Error: {err}"

    def __init__(self: Self) -> None:
        super().__init__(value=self.NOT_APPLIED)

    def not_applied(self: Self) -> None:
        self.value = self.NOT_APPLIED

    def applied(self: Self) -> None:
        self.value = self.APPLIED

    def error(self: Self, err: Exception) -> None:
        self.value = self.ERROR.format(err=err)


class ConfigCallback(Protocol):
    def __call__(self: Self, widget: ConfigWidget) -> None: ...


class ConfigWidget(widgets.VBox):
    def __init__(self: Self, client: Client) -> None:
        # Current settings may include things not in the config
        self._settings = client.settings

        # Serial settings
        self._port_widget = PortWidget(client)
        self._include_eighth_data_bit_widget = IncludeEighthDataBitWidget(client)

        # Other settings
        self._language_widget = LanguageWidget(client)
        self._software_select_response_widget = SoftwareSelectResponseWidget(client)
        self._lf_when_line_full_widget = LFWhenLineFullWidget(client)
        self._print_commands_widget = PrintCommandsWidget(client)
        self._auto_lf_after_cr_widget = AutoLFAfterCRWidget(client)
        self._slashed_zero_widget = SlashedZeroWidget(client)
        self._perforation_skip_widget = PerforationSkipWidget(client)

        self._left_margin_widget = LeftMarginWidget(client)
        self._page_length_widget = PageLengthWidget(client)
        self._pitch_widget = PitchWidget(client)

        # TODO: tab stops

        self._line_spacing_widget = LineSpacingWidget(client)

        self._line_spacing_widget.layout.width = "75%"

        self._cr_insertion_widget = CRInsertionWidget(client)
        self._paper_out_sensor_widget = PaperOutSensorWidget(client)

        self._quality_widget = QualityWidget(client)
        self._emoji_codes_widget = EmojiCodesWidget(client)

        # Path
        self._path_widget = ConfigPathWidget()

        self._apply_button = ApplyButtonWidget()
        self._apply_status = ApplyStatusWidget()

        super().__init__(
            [
                widgets.Accordion(
                    titles=("Common Settings", "Advanced Settings"),
                    selected_index=0,
                    children=[
                        # TODO: Right justify labels
                        widgets.VBox(
                            [
                                Label("Page Settings"),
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
                                Label("Formatting"),
                                widgets.VBox(
                                    [
                                        self._language_widget,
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
                        ),
                        widgets.VBox(
                            [
                                self._lf_when_line_full_widget,
                                self._auto_lf_after_cr_widget,
                                self._cr_insertion_widget,
                                self._paper_out_sensor_widget,
                                self._print_commands_widget,
                                self._software_select_response_widget,
                                self._include_eighth_data_bit_widget,
                            ]
                        ),
                    ],
                ),
                self._path_widget,
                widgets.HBox(
                    [
                        self._apply_button,
                        self._apply_status,
                    ]
                ),
            ]
        )

    @property
    def settings(self: Self) -> Settings:
        # TODO: Rewrite
        self._settings.left_margin = self._left_margin_widget.left_margin
        self._settings.page_length = self._page_length_widget.page_length
        self._settings.language = self._language_widget.language
        self._settings.slashed_zero = self._slashed_zero_widget.slashed_zero
        self._settings.pitch = self._pitch_widget.pitch
        self._settings.distance_between_lines = (
            self._line_spacing_widget.distance_between_lines
        )
        self._settings.lf_when_line_full = (
            self._lf_when_line_full_widget.lf_when_line_full
        )
        self._settings.auto_lf_after_cr = self._auto_lf_after_cr_widget.auto_lf_after_cr
        self._settings.cr_insertion = self._cr_insertion_widget.cr_insertion
        self._settings.perforation_skip = self._perforation_skip_widget.perforation_skip
        self._settings.paper_out_sensor = self._paper_out_sensor_widget.paper_out_sensor
        self._settings.print_commands = self._print_commands_widget.print_commands
        self._settings.quality = self._quality_widget.quality
        self._settings.software_select_response = (
            self._software_select_response_widget.software_select_response
        )
        self._settings.include_eighth_data_bit = (
            self._include_eighth_data_bit_widget.include_eighth_data_bit
        )

        return self._settings

    @settings.setter
    def settings(self: Self, settings: Settings) -> None:
        # TODO: Rewrite
        self._settings = settings

        self._left_margin_widget.left_margin = settings.left_margin
        self._page_length_widget.page_length = settings.page_length
        self._language_widget.language = settings.language
        self._slashed_zero_widget.slashed_zero = settings.slashed_zero
        self._pitch_widget.pitch = settings.pitch
        self._line_spacing_widget.distance_between_lines = (
            settings.distance_between_lines
        )
        self._lf_when_line_full_widget.lf_when_line_full = settings.lf_when_line_full
        self._auto_lf_after_cr_widget.auto_lf_after_cr = settings.auto_lf_after_cr
        self._cr_insertion_widget.cr_insertion = settings.cr_insertion
        self._perforation_skip_widget.perforation_skip = settings.perforation_skip
        self._paper_out_sensor_widget.paper_out_sensor = settings.paper_out_sensor
        self._print_commands_widget.print_commands = settings.print_commands
        self._quality_widget.quality = settings.quality
        self._software_select_response_widget.software_select_response = (
            settings.software_select_response
        )
        self._include_eighth_data_bit_widget.include_eighth_data_bit = (
            settings.include_eighth_data_bit
        )

        self.applied()

    def apply(self: Self, connection: Connection) -> None:
        commands = apply_settings(self.settings)
        try:
            connection.write(commands)
            self.applied()
        except Exception as exc:
            self.error(exc)
            raise

        self.applied()

    def not_applied(self: Self) -> None:
        self._apply_status.not_applied()

    def applied(self: Self) -> None:
        self._apply_status.applied()

    def error(self: Self, err: Exception) -> None:
        self._apply_status.error(err)

    def on_apply(self: Self, callback: ConfigCallback) -> None:
        def cb(button: widgets.Button) -> None:
            callback(self)

        self._apply_button.on_click(cb)
