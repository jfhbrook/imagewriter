import pytest

from imagewriter.base.character import Language
from imagewriter.base.pitch import Pitch
from imagewriter.base.print import PrintCommands
from imagewriter.base.quality import Quality
from imagewriter.base.settings import Settings
from imagewriter.base.switch import DIPSwitches, SoftwareSwitches
from imagewriter.base.units import Inch


def test_default_settings(
    dip_switches: DIPSwitches, software_switches: SoftwareSwitches, settings: Settings
) -> None:
    # dip switches
    assert settings.language == dip_switches.language
    assert settings.page_length.inches == dip_switches.form_length
    assert settings.perforation_skip == dip_switches.perforation_skip
    assert settings.pitch == dip_switches.pitch

    # software switches
    assert settings.language == software_switches.language
    assert (
        settings.software_select_response
        != software_switches.software_select_response_disabled
    )
    assert settings.lf_when_line_full == software_switches.lf_when_line_full
    assert settings.print_commands == software_switches.print_commands
    assert settings.auto_lf_after_cr == software_switches.auto_lf_after_cr
    assert settings.slashed_zero is software_switches.slashed_zero
    assert settings.perforation_skip != software_switches.perforation_skip_disabled
    assert settings.include_eighth_data_bit != software_switches.ignore_eighth_data_bit

    # boundaries
    assert settings.left_margin.inches == 0
    assert settings.page_length.inches == 11
    # fonts and pitch
    assert settings.language == Language.AMERICAN
    assert not settings.slashed_zero
    assert settings.pitch == Pitch.ELITE
    # motion and insertion
    assert len(settings.tab_stops) == 0
    assert settings.distance_between_lines.picas == 1
    assert not settings.lf_when_line_full
    assert not settings.auto_lf_after_cr
    assert not settings.cr_insertion
    assert not settings.perforation_skip
    # paper
    assert settings.paper_out_sensor
    # print commands
    assert settings.print_commands == PrintCommands.CR_LF_AND_FF
    # quality
    assert settings.quality == Quality.DRAFT
    # select
    assert not settings.software_select_response
    # serial
    assert not settings.include_eighth_data_bit


def test_settings_replace(settings: Settings, anti_settings: Settings) -> None:
    assert anti_settings != settings

    assert (
        anti_settings.software_switches.switches & settings.software_switches.switches
        == set()
    )

    for name in [
        "left_margin",
        "page_length",
        "pitch",
        "tab_stops",
        "distance_between_lines",
        "lines_per_inch",
        "cr_insertion",
        "paper_out_sensor",
        "quality",
        "emoji_codes",
    ]:
        assert getattr(anti_settings, name) != getattr(settings, name)


def test_settings_apply(settings: Settings, anti_settings: Settings) -> None:
    Settings.apply(settings, anti_settings)
    assert anti_settings != settings

    assert (
        anti_settings.software_switches.switches == settings.software_switches.switches
    )

    for name in [
        "left_margin",
        "page_length",
        "pitch",
        "tab_stops",
        "distance_between_lines",
        "lines_per_inch",
        "cr_insertion",
        "paper_out_sensor",
        "quality",
        "emoji_codes",
    ]:
        assert getattr(anti_settings, name) == getattr(settings, name)


@pytest.fixture
def settings_with_tab_stops(settings: Settings) -> Settings:
    settings.tab_stops.append(1)
    settings.tab_stops.append(Inch(2))

    return settings


# def test_settings_repr(settings_with_tab_stops: Settings, snapshot) -> None:
#     assert repr(settings_with_tab_stops) == snapshot


def test_settings_str(settings_with_tab_stops: Settings, snapshot) -> None:
    assert str(settings_with_tab_stops) == snapshot


def test_settings_format(settings_with_tab_stops: Settings, snapshot) -> None:
    assert settings_with_tab_stops.format() == snapshot
