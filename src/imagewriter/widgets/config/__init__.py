from typing import Protocol, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client
from imagewriter.widgets.base.switch import DIPSwitchesWidget
from imagewriter.widgets.config.apply import ApplyWidget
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
from imagewriter.widgets.config.pitch import PitchWidget
from imagewriter.widgets.config.print import PrintCommandsWidget
from imagewriter.widgets.config.quality import QualityWidget
from imagewriter.widgets.config.select import SoftwareSelectResponseWidget
from imagewriter.widgets.config.serial import IncludeEighthDataBitWidget, PortWidget
from imagewriter.widgets.toolkit import header


class ConfigCallback(Protocol):
    def __call__(self: Self, widget: ConfigWidget) -> None: ...


class ConfigWidget(widgets.VBox):
    def __init__(self: Self, client: Client) -> None:
        self.port = PortWidget(client)

        connection = widgets.VBox([header("Connection"), self.port])

        self.left_margin = LeftMarginWidget(client)
        self.page_length = PageLengthWidget(client)
        self.perforation_skip = PerforationSkipWidget(client)
        # TODO: tab stops

        layout = widgets.VBox(
            [
                header("Layout"),
                widgets.VBox(
                    [
                        self.left_margin,
                        self.page_length,
                        self.perforation_skip,
                    ]
                ),
            ]
        )

        self.pitch = PitchWidget(client)
        self.quality = QualityWidget(client)
        self.line_spacing = LineSpacingWidget(client)
        self.slashed_zero = SlashedZeroWidget(client)
        self.emoji_codes = EmojiCodesWidget(client)

        formatting = widgets.VBox(
            [
                header("Formatting"),
                widgets.VBox(
                    [
                        self.pitch,
                        self.quality,
                        self.slashed_zero,
                        self.line_spacing,
                    ]
                ),
            ]
        )

        common = widgets.VBox([connection, layout, formatting])

        self.include_eighth_data_bit = IncludeEighthDataBitWidget(client)
        self.language = LanguageWidget(client)
        self.lf_when_line_full = LFWhenLineFullWidget(client)
        self.auto_lf_after_cr = AutoLFAfterCRWidget(client)
        self.cr_insertion = CRInsertionWidget(client)
        self.print_commands = PrintCommandsWidget(client)
        self.paper_out_sensor = PaperOutSensorWidget(client)
        self.software_select_response = SoftwareSelectResponseWidget(client)

        advanced = widgets.VBox(
            [
                header("Connection"),
                self.include_eighth_data_bit,
                header("Text and Encoding"),
                self.language,
                header("Motion"),
                self.lf_when_line_full,
                self.auto_lf_after_cr,
                self.cr_insertion,
                header("Hardware State"),
                self.print_commands,
                self.paper_out_sensor,
                self.software_select_response,
            ]
        )

        self.dip_switches = DIPSwitchesWidget(client)

        self.apply = ApplyWidget(client)

        super().__init__(
            [
                widgets.Accordion(
                    titles=("Common Settings", "Advanced Settings", "DIP Switches"),
                    selected_index=0,
                    children=[common, advanced, self.dip_switches],
                ),
                self.apply,
            ]
        )
