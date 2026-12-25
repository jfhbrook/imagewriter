from dataclasses import fields, replace
from typing import Any, Self

from imagewriter.base.settings import Settings
from imagewriter.base.switch import DIPSwitches
from imagewriter.config import Config
from imagewriter.config.field_ import F
from imagewriter.container import Container
from imagewriter.test import TestPage


def get_config(container: Container) -> Config:
    config = container.config()
    settings = container.settings()

    for f in fields(Config):
        if F(f).is_setting:
            value = getattr(settings, f.name)
            setattr(config, f.name, value)

    return config


class Client:
    def __init__(self: Self, container: Container | None = None) -> None:
        self.container = container if container is not None else Container()
        self.config = get_config(self.container)
        self.container.config.override(self.config)

    def update_config(self: Self, **kwargs: Any) -> None:
        self.config = replace(self.config, **kwargs)
        self.container.config.override(self.config)

    @property
    def port(self: Self) -> str:
        return self.config.port

    @port.setter
    def port(self: Self, port: str) -> None:
        self.container.port.override(port)

    @property
    def dip_switches(self: Self) -> DIPSwitches:
        return self.container.dip_switches()

    @property
    def settings(self: Self) -> Settings:
        return self.container.settings()

    @settings.setter
    def settings(self: Self, settings: Settings) -> None:
        self.container.settings.override(settings)

    @property
    def test_page(self: Self) -> TestPage:
        return TestPage(self.container)
