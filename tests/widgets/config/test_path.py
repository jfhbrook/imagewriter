from pathlib import Path
from unittest.mock import patch

from imagewriter.config.path import DEFAULT_CONFIG_FILE_PATH
from imagewriter.widgets.config.path import ConfigPathWidget


def test_config_path() -> None:
    with patch.object(Path, "exists", return_value=False):
        widget = ConfigPathWidget()

    assert widget.options == (
        str(DEFAULT_CONFIG_FILE_PATH),
        "/etc/imagewriter/config.yaml",
    )
    assert widget.value == str(DEFAULT_CONFIG_FILE_PATH)
    assert widget.path == DEFAULT_CONFIG_FILE_PATH

    widget.path = Path("/etc/imagewriter/config.yaml")

    assert widget.path == Path("/etc/imagewriter/config.yaml")
    assert widget.value == "/etc/imagewriter/config.yaml"


def test_config_path_exists() -> None:
    with patch.object(Path, "exists", return_value=True):
        widget = ConfigPathWidget()

    assert widget.options == (
        str(DEFAULT_CONFIG_FILE_PATH),
        str(DEFAULT_CONFIG_FILE_PATH.with_suffix(".yml")),
        "/etc/imagewriter/config.yaml",
        "/etc/imagewriter/config.yml",
    )

    assert widget.path == DEFAULT_CONFIG_FILE_PATH
