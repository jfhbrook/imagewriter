import pytest

from imagewriter.base.character import Language
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.switch import DIPSwitches
from imagewriter.base.units import Inch
from imagewriter.config.map import (
    DIPSwitchMapper,
    DistanceMapper,
    LanguageMapper,
    PitchMapper,
    PrintCommandsMapper,
    QualityMapper,
    TabStopsMapper,
)


def test_pitch_mapper(snapshot) -> None:
    mapper = PitchMapper()

    assert mapper.from_("Extended") == Pitch.EXTENDED
    assert mapper.to(Pitch.EXTENDED) == "Extended"

    mapper.validate("Extended")

    with pytest.raises(ValueError) as exc_info:
        mapper.validate("pony")

    assert str(exc_info.value) == snapshot


def test_quality_mapper(snapshot) -> None:
    mapper = QualityMapper()

    assert mapper.from_("draft") == Quality.DRAFT
    assert mapper.from_("correspondence") == Quality.CORRESPONDENCE
    assert mapper.from_("NLQ") == Quality.NEAR_LETTER_QUALITY
    assert mapper.from_("nlq") == Quality.NEAR_LETTER_QUALITY
    assert mapper.from_("near letter quality") == Quality.NEAR_LETTER_QUALITY
    assert mapper.to(Quality.DRAFT) == "draft"

    mapper.validate("draft")

    with pytest.raises(ValueError) as exc_info:
        mapper.validate("pony")

    assert str(exc_info.value) == snapshot


def test_language_mapper(snapshot) -> None:
    mapper = LanguageMapper()

    assert mapper.from_("American") == Language.AMERICAN
    assert mapper.to(Language.AMERICAN) == "American"

    mapper.validate("American")

    with pytest.raises(ValueError) as exc_info:
        mapper.validate("pony")

    assert str(exc_info.value) == snapshot


def test_print_commands_mapper(snapshot) -> None:
    mapper = PrintCommandsMapper()

    assert mapper.from_(["cr"]) == PrintCommands.CR_ONLY
    assert mapper.from_(["cr", "lf", "ff"]) == PrintCommands.CR_LF_AND_FF

    mapper.validate(["cr"])
    mapper.validate(["cr", "lf", "ff"])

    for case in [[], ["cr", "lf"], ["cr", "pony"]]:
        with pytest.raises(ValueError) as exc_info:
            mapper.validate(case)

        assert str(exc_info.value) == snapshot


def test_dip_switch_mapper(dip_switches: DIPSwitches, snapshot) -> None:
    mapper = DIPSwitchMapper()

    assert mapper.from_(["1-6", "2-1", "2-2"]).switches == dip_switches.switches
    assert mapper.to(dip_switches) == ["1-6", "2-1", "2-2"]

    mapper.validate(["1-6", "2-1", "2-2"])

    with pytest.raises(ValueError) as exc_info:
        mapper.validate(["pony"])

    assert str(exc_info.value) == snapshot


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
