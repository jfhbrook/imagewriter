from typing import Any

from imagewriter.base.motion import LineSpacing, LineSpacingKind
from imagewriter.base.units import Point
from imagewriter.client import Client
from imagewriter.widgets.config.motion import (
    AutoLFAfterCRWidget,
    CRInsertionWidget,
    LFWhenLineFullWidget,
    LineSpacingWidget,
    PerforationSkipWidget,
)


def assert_line_spacing(
    line_spacing: LineSpacing | None, kind: LineSpacingKind, value: Any
) -> None:
    assert line_spacing is not None
    assert line_spacing.kind == kind

    if kind == LineSpacingKind.LINES_PER_INCH:
        assert line_spacing.lines_per_inch == value
    else:
        assert line_spacing.distance_between_lines == value


def test_line_spacing_init(client: Client) -> None:
    widget = LineSpacingWidget(client)

    assert_line_spacing(client.config.line_spacing, LineSpacingKind.LINES_PER_INCH, 6)
    assert_line_spacing(widget.setting, LineSpacingKind.LINES_PER_INCH, 6)

    assert widget.stack.selected_index == 1
    assert widget.lines_per_inch.value == "6"


def test_line_spacing_lines_per_inch(client: Client) -> None:
    widget = LineSpacingWidget(client)

    widget.setting = LineSpacing(lines_per_inch=8)

    assert_line_spacing(client.config.line_spacing, LineSpacingKind.LINES_PER_INCH, 8)
    assert_line_spacing(widget.setting, LineSpacingKind.LINES_PER_INCH, 8)

    assert widget.stack.selected_index == 1
    assert widget.lines_per_inch.value == "8"


def test_line_spacing_distance_between_lines(client: Client) -> None:
    widget = LineSpacingWidget(client)

    widget.setting = LineSpacing(distance_between_lines=Point(2))

    assert_line_spacing(
        client.config.line_spacing, LineSpacingKind.DISTANCE_BETWEEN_LINES, Point(2)
    )
    assert_line_spacing(
        widget.setting, LineSpacingKind.DISTANCE_BETWEEN_LINES, Point(2)
    )

    assert widget.stack.selected_index == 0
    assert widget.distance_between_lines.distance == Point(2)


def test_lf_when_line_full(client: Client) -> None:
    widget = LFWhenLineFullWidget(client)

    assert client.config.lf_when_line_full
    assert widget.setting
    assert widget.widget.value == "Yes"

    widget.setting = False

    assert not client.config.lf_when_line_full
    assert not widget.setting
    assert widget.widget.value == "No"


def test_auto_lf_after_cr(client: Client) -> None:
    widget = AutoLFAfterCRWidget(client)

    assert not client.config.auto_lf_after_cr
    assert not widget.setting
    assert widget.widget.value == "No"

    widget.setting = True

    assert client.config.auto_lf_after_cr
    assert widget.setting
    assert widget.widget.value == "Yes"


def test_cr_insertion(client: Client) -> None:
    widget = CRInsertionWidget(client)

    assert not client.config.cr_insertion
    assert not widget.setting
    assert widget.widget.value == "No"

    widget.setting = True

    assert client.config.cr_insertion
    assert widget.setting
    assert widget.widget.value == "Yes"


def test_perforation_skip(client: Client) -> None:
    widget = PerforationSkipWidget(client)

    assert client.config.perforation_skip
    assert widget.setting
    assert widget.widget.value == "Yes"

    widget.setting = False

    assert not client.config.perforation_skip
    assert not widget.setting
    assert widget.widget.value == "No"
