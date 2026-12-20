from typing import Self

from imagewriter.base.settings import Settings
from imagewriter.base.switch import DIPSwitches
from imagewriter.config import Config
from imagewriter.connection import Connection
from imagewriter.container import Container
from imagewriter.test import TestPage


class Client:
    def __init__(self: Self, container: Container) -> None:
        self.container = container
        self._connection: Connection | None = None

    @property
    def config(self: Self) -> Config:
        return self.container.config()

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
