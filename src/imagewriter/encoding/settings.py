from imagewriter.base.settings import LineSpacingKind, Settings
from imagewriter.encoding.base import Command
from imagewriter.encoding.boundaries import SetLeftMargin, SetPageLength
from imagewriter.encoding.motion import (
    SetCRInsertion,
    SetDistanceBetweenLines,
    SetLinesPerInch,
    reset_tabs,
    to_tab_stops,
)
from imagewriter.encoding.paper import SetPaperOutSensor
from imagewriter.encoding.pitch import SetPitch
from imagewriter.encoding.quality import SetQuality
from imagewriter.encoding.switch import apply_software_switches


def line_spacing_command(settings: Settings) -> Command:
    line_spacing = settings.line_spacing

    if line_spacing.kind == LineSpacingKind.LINES_PER_INCH:
        return SetLinesPerInch(line_spacing.lines_per_inch)

    return SetDistanceBetweenLines(line_spacing.distance_between_lines)


def apply_settings(settings: Settings) -> list[Command]:
    return [
        *apply_software_switches(settings.software_switches),
        SetCRInsertion(settings.cr_insertion),
        SetPaperOutSensor(settings.paper_out_sensor),
        SetPitch(settings.pitch),
        SetQuality(settings.quality),
        SetLeftMargin(settings.left_margin, settings.pitch),
        SetPageLength(settings.page_length),
        line_spacing_command(settings),
        *reset_tabs(to_tab_stops(settings.tab_stops, settings.pitch)),
    ]
