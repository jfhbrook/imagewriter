import pytest

from imagewriter.container import Container
from tests.helpers import Config, ConfigFixture


@pytest.mark.parametrize(
    "name",
    [
        "well_formed",
        # "complete",
        # "no_dip_switches",
        # "distance_between_lines"
    ],
)
def test_config_settings(
    name: str, config_fixture: ConfigFixture, container: Container, snapshot
) -> None:
    config: Config = getattr(config_fixture, name)()

    with container.config.override(config):
        settings = container.settings()

        assert settings == snapshot
