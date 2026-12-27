import pytest

from imagewriter.base.motion import LineSpacing, LineSpacingKind
from imagewriter.base.units import Inch


def test_line_spacing_init_lines_per_inch() -> None:
    line_spacing = LineSpacing(lines_per_inch=8)

    assert line_spacing.kind == LineSpacingKind.LINES_PER_INCH
    assert line_spacing.lines_per_inch == 8
    assert line_spacing.distance_between_lines == Inch(1 / 8)


def test_line_spacing_init_distance_between_lines() -> None:
    line_spacing = LineSpacing(distance_between_lines=Inch(1))

    assert line_spacing.kind == LineSpacingKind.DISTANCE_BETWEEN_LINES
    assert line_spacing.distance_between_lines == Inch(1)

    with pytest.raises(ValueError):
        line_spacing.lines_per_inch  # noqa


def test_line_spacing_init_lines_no_args() -> None:
    line_spacing = LineSpacing()

    assert line_spacing.kind == LineSpacingKind.LINES_PER_INCH
    assert line_spacing.lines_per_inch == 6
    assert line_spacing.distance_between_lines == Inch(1 / 6)
