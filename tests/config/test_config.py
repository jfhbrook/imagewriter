import pytest

from tests.helpers import ConfigFixture


def test_well_formed_config(config_fixture: ConfigFixture, snapshot) -> None:
    config = config_fixture.well_formed()
    assert config == snapshot
    assert config.as_written == snapshot


def test_complete_config(config_fixture: ConfigFixture, snapshot) -> None:
    config = config_fixture.complete()
    assert config == snapshot
    assert config.as_written == snapshot


def test_no_dip_switches_config(config_fixture: ConfigFixture, snapshot) -> None:
    config = config_fixture.no_dip_switches()
    assert config == snapshot
    assert config.as_written == snapshot


def test_incorrect_types_config(config_fixture: ConfigFixture, snapshot) -> None:
    with pytest.raises(ValueError) as exc_info:
        config_fixture.incorrect_types()
    assert exc_info.value == snapshot


def test_exclusive_config(config_fixture: ConfigFixture, snapshot) -> None:
    with pytest.raises(ValueError) as exc_info:
        config_fixture.exclusive()
    assert str(exc_info.value) == snapshot


def test_distance_between_lines_config(config_fixture: ConfigFixture, snapshot) -> None:
    config = config_fixture.distance_between_lines()
    assert config == snapshot
    assert config.as_written == snapshot
