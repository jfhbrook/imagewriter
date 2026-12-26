from imagewriter.base.settings import Settings
from imagewriter.encoding.base import Command
from imagewriter.encoding.boundaries import SetLeftMargin, SetPageLength
from imagewriter.encoding.motion import (
    SetCRInsertion,
    reset_tabs,
    set_line_spacing,
    to_tab_stops,
)
from imagewriter.encoding.paper import SetPaperOutSensor
from imagewriter.encoding.pitch import SetPitch
from imagewriter.encoding.quality import SetQuality
from imagewriter.encoding.switch import apply_software_switches


def apply_settings(settings: Settings) -> list[Command]:
    return [
        *apply_software_switches(settings.software_switches),
        SetCRInsertion(settings.cr_insertion),
        SetPaperOutSensor(settings.paper_out_sensor),
        SetPitch(settings.pitch),
        SetQuality(settings.quality),
        SetLeftMargin(settings.left_margin, settings.pitch),
        SetPageLength(settings.page_length),
        set_line_spacing(settings.line_spacing),
        *reset_tabs(to_tab_stops(settings.tab_stops, settings.pitch)),
    ]
