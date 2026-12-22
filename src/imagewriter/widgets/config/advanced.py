from typing import Self

import ipywidgets as widgets  # type: ignore

from imagewriter.client import Client
from imagewriter.widgets.config.character import LanguageWidget
from imagewriter.widgets.config.motion import (
    AutoLFAfterCRWidget,
    CRInsertionWidget,
    LFWhenLineFullWidget,
)
from imagewriter.widgets.config.paper import PaperOutSensorWidget
from imagewriter.widgets.config.print import PrintCommandsWidget
from imagewriter.widgets.config.select import SoftwareSelectResponseWidget
from imagewriter.widgets.config.serial import IncludeEighthDataBitWidget
from imagewriter.widgets.toolkit import header


class AdvancedConfigWidget(widgets.VBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        self._language_widget = LanguageWidget(client)
        self._lf_when_line_full_widget = LFWhenLineFullWidget(client)
        self._auto_lf_after_cr_widget = AutoLFAfterCRWidget(client)
        self._cr_insertion_widget = CRInsertionWidget(client)
        self._print_commands_widget = PrintCommandsWidget(client)
        self._paper_out_sensor_widget = PaperOutSensorWidget(client)
        self._software_select_response_widget = SoftwareSelectResponseWidget(client)
        self._include_eighth_data_bit_widget = IncludeEighthDataBitWidget(client)

        super().__init__(
            [
                header("Connection"),
                self._include_eighth_data_bit_widget,
                header("Text and Encoding"),
                self._language_widget,
                header("Motion"),
                self._lf_when_line_full_widget,
                self._auto_lf_after_cr_widget,
                self._cr_insertion_widget,
                header("Hardware State"),
                self._print_commands_widget,
                self._paper_out_sensor_widget,
                self._software_select_response_widget,
            ]
        )
