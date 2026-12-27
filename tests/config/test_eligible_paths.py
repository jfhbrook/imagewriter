from pathlib import Path

from imagewriter.config.path import DEFAULT_CONFIG_FILE_PATH, eligible_config_paths


def test_eligible_config_paths() -> None:
    paths = eligible_config_paths({})

    assert paths == [
        DEFAULT_CONFIG_FILE_PATH,
        DEFAULT_CONFIG_FILE_PATH.with_suffix(".yml"),
        Path("/etc/imagewriter/config.yaml"),
        Path("/etc/imagewriter/config.yml"),
    ]


def test_eligible_config_paths_env() -> None:
    paths = eligible_config_paths(
        {"IMAGEWRITER_CONFIG": "/srv/imagewriter/config.yaml"}
    )

    assert paths == [
        Path("/srv/imagewriter/config.yaml"),
        DEFAULT_CONFIG_FILE_PATH,
        DEFAULT_CONFIG_FILE_PATH.with_suffix(".yml"),
        Path("/etc/imagewriter/config.yaml"),
        Path("/etc/imagewriter/config.yml"),
    ]
