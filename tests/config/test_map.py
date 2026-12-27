from enum import Enum
from typing import Any

import pytest

from imagewriter.base.character import Language
from imagewriter.base.motion import LineSpacingKind
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.switch import DIPSwitches
from imagewriter.base.units import Inch, Pica
from imagewriter.config.map import (
    DIPSwitchMapper,
    DistanceMapper,
    EnumMapper,
    LineSpacingMapper,
    PrintCommandsMapper,
    QualityMapper,
    TabStopsMapper,
)


@pytest.mark.parametrize(
    "cls,cases,error_cases",
    [
        (
            Pitch,
            [
                ("Extended", Pitch.EXTENDED),
            ],
            ["pony"],
        ),
        (Language, [("American", Language.AMERICAN)], ["pony"]),
    ],
)
def test_enum_mapper(
    cls: type[Enum], cases: list[tuple[Any, Any]], error_cases: list[Any], snapshot
) -> None:

    mapper = EnumMapper(cls)

    for from_, to in cases:
        assert mapper.from_(from_) == to
        assert mapper.to(to) == from_
        mapper.validate(from_)

    for case in error_cases:
        with pytest.raises(ValueError) as exc_info:
            mapper.validate(case)

        assert str(exc_info) == snapshot


def test_distance_mapper(snapshot) -> None:
    mapper = DistanceMapper()

    assert mapper.from_("11 in") == Inch(11)
    assert mapper.from_("11.5 in") == Inch(11.5)
    assert mapper.from_("0.5 in") == Inch(0.5)
    assert mapper.to(Inch(11)) == "11 in"
    assert mapper.to(Inch(11.5)) == "11.5 in"
    assert mapper.to(Inch(0.5)) == "0.5 in"

    mapper.validate("11 in")
    mapper.validate("11.5 in")
    mapper.validate("0.5 in")

    with pytest.raises(ValueError) as exc_info:
        mapper.validate("pony")

    assert str(exc_info.value) == snapshot


def test_dip_switch_mapper(dip_switches: DIPSwitches, snapshot) -> None:
    mapper = DIPSwitchMapper()

    assert mapper.from_(["1-6", "2-1", "2-2"]).switches == dip_switches.switches
    assert mapper.to(dip_switches) == ["1-6", "2-1", "2-2"]

    mapper.validate(["1-6", "2-1", "2-2"])

    with pytest.raises(ValueError) as exc_info:
        mapper.validate(["pony"])

    assert str(exc_info.value) == snapshot


def test_print_commands_mapper(snapshot) -> None:
    mapper = PrintCommandsMapper()

    assert mapper.from_(["CR"]) == PrintCommands.CR_ONLY
    assert mapper.from_(["CR", "LF", "FF"]) == PrintCommands.CR_LF_AND_FF

    mapper.validate(["CR"])
    mapper.validate(["CR", "LF", "FF"])

    for case in [[], ["CR", "LF"], ["CR", "pony"]]:
        with pytest.raises(ValueError) as exc_info:
            mapper.validate(case)

        assert str(exc_info.value) == snapshot


def test_tab_stops_mapper(snapshot) -> None:
    mapper = TabStopsMapper()

    assert mapper.from_(["11 in"]) == [Inch(11)]
    assert mapper.from_(["11.5 in"]) == [Inch(11.5)]
    assert mapper.from_(["0.5 in"]) == [Inch(0.5)]
    assert mapper.to([Inch(11)]) == ["11 in"]
    assert mapper.to([Inch(11.5)]) == ["11.5 in"]
    assert mapper.to([Inch(0.5)]) == ["0.5 in"]

    mapper.validate(["11 in"])
    mapper.validate(["11.5 in"])
    mapper.validate(["0.5 in"])

    with pytest.raises(ValueError) as exc_info:
        mapper.validate(["pony"])

    assert str(exc_info.value) == snapshot

    with pytest.raises(ValueError) as exc_info:
        mapper.validate("pony")

    assert str(exc_info.value) == snapshot


def test_distance_between_lines_mapper(snapshot) -> None:
    mapper = LineSpacingMapper()

    from_ = mapper.from_({"distance_between_lines": "0.5 in"})

    assert from_ is not None
    assert from_.kind == LineSpacingKind.DISTANCE_BETWEEN_LINES
    assert from_.distance_between_lines == Inch(0.5)

    with pytest.raises(ValueError):
        from_.lines_per_inch  # noqa

    from_ = mapper.from_({"distance_between_lines": "1 p"})

    assert from_ is not None
    assert from_.kind == LineSpacingKind.DISTANCE_BETWEEN_LINES
    assert from_.distance_between_lines == Pica(1)

    assert from_.lines_per_inch == 6

    mapper.validate({"distance_between_lines": "0.5 in"})

    with pytest.raises(ValueError) as exc_info:
        mapper.validate({"distance_between_lines": "0.5"})

    assert str(exc_info.value) == snapshot


def test_lines_per_inch_mapper(snapshot) -> None:
    mapper = LineSpacingMapper()

    from_ = mapper.from_({"lines_per_inch": 8})

    assert from_ is not None
    assert from_.kind == LineSpacingKind.LINES_PER_INCH
    assert from_.lines_per_inch == 8
    assert from_.distance_between_lines == Inch(1 / 8)

    from_ = mapper.from_({})

    assert from_ is not None
    assert from_.kind == LineSpacingKind.LINES_PER_INCH
    assert from_.lines_per_inch == 6
    assert from_.distance_between_lines == Pica(1)

    with pytest.raises(ValueError) as exc_info:
        mapper.validate({"lines_per_inch": 7})

    assert str(exc_info.value) == snapshot


def test_quality_mapper(snapshot) -> None:
    mapper = QualityMapper()

    assert mapper.from_("Draft") == Quality.DRAFT
    assert mapper.from_("Correspondence") == Quality.CORRESPONDENCE
    assert mapper.from_("NLQ") == Quality.NEAR_LETTER_QUALITY
    assert mapper.to(Quality.DRAFT) == "Draft"

    mapper.validate("Draft")

    with pytest.raises(ValueError) as exc_info:
        mapper.validate("pony")

    assert str(exc_info.value) == snapshot
