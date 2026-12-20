import os
from collections.abc import Generator
from concurrent.futures import Executor, ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path

import structlog
from dependency_injector import containers, providers

from imagewriter.base.character import Language
from imagewriter.base.settings import Settings
from imagewriter.base.switch import DIPSwitches, SoftwareSwitches
from imagewriter.config import (
    Config,
    find_config_path,
)
from imagewriter.connection import Connection
from imagewriter.debug import SerialStateObserver
from imagewriter.render import DocumentRenderer, PandocRenderer, RichTextBuilder
from imagewriter.serial import Serial
from imagewriter.test import TestPage

logger = structlog.get_logger()


def provide_config(config_path: Path) -> Config:
    return Config.load(config_path)


# TODO: Remove this after rewriting widgets
def provide_port(config: Config) -> str:
    return config.port


def provide_dip_switches(config: Config) -> DIPSwitches:
    return config.dip_switches


def provide_software_switches(dip_switches: DIPSwitches) -> SoftwareSwitches:
    return SoftwareSwitches.defaults(dip_switches)


def provide_settings(
    config: Config, dip_switches: DIPSwitches, software_switches: SoftwareSwitches
) -> Settings:
    settings = Settings(dip_switches, software_switches)

    settings = Settings.replace(settings, **config.settings)

    return settings


def provide_language(settings: Settings) -> Language:
    return settings.language


def provide_emoji_codes(settings: Settings) -> bool:
    return settings.emoji_codes


@contextmanager
def provide_executor() -> Generator[Executor]:
    executor = ThreadPoolExecutor()

    yield executor

    executor.shutdown(wait=False, cancel_futures=True)


@contextmanager
def provide_serial(config: Config, dip_switches: DIPSwitches) -> Generator[Serial]:
    with Serial(
        port=config.port,
        baudrate=dip_switches.baud_rate,
        protocol=dip_switches.protocol,
    ) as serial:
        yield serial


@contextmanager
def provide_connection(serial: Serial, executor: Executor) -> Generator[Connection]:
    connection = Connection(serial=serial, executor=executor)

    # TODO: await connection.write(apply_settings(settings))

    yield connection

    connection.shutdown()


class Container(containers.DeclarativeContainer):
    """
    A dependency injection container for various ImageWriter II entities.

    Attributes:
        dip_switches: The default DIP switches for an ImageWriter II printer sold in
                      America
        settings: Sensible settings for an ImageWriter II printer sold in America
        executor: A shared `concurrent.futures.Executor` instance
        serial: A serial connection
        observer: A serial state observer
        connection: A managed ImageWriter II connection
        rich_text_builder: A builder for rich text
        document_renderer: A class for rendering Documents
        pandoc_renderer: A class for rendering text documents with `pandoc`
        test_page: A class for rendering test pages
    """

    env = providers.Object(os.environ)

    config_path = providers.Factory(find_config_path, env=env)

    config = providers.Factory(provide_config, config_path)

    port = providers.Factory(provide_port, config=config)

    dip_switches = providers.Callable(provide_dip_switches, config=config)

    software_switches = providers.Callable(
        provide_software_switches, dip_switches=dip_switches
    )

    settings = providers.Callable(
        provide_settings,
        dip_switches=dip_switches,
        software_switches=software_switches,
        config=config,
    )

    # Individual configuration from settings
    language = providers.Callable(provide_language, settings=settings)
    emoji_codes = providers.Callable(provide_emoji_codes, settings=settings)

    # Persistent connection stuff
    executor = providers.Resource(provide_executor)

    serial = providers.Resource(
        provide_serial, config=config, dip_switches=dip_switches
    )
    observer = providers.Factory(SerialStateObserver, serial=serial, executor=executor)
    connection = providers.Resource(
        provide_connection, serial=serial, executor=executor
    )

    # Rendering
    rich_text_builder = providers.Factory(RichTextBuilder, settings=settings)
    document_renderer = providers.Factory(DocumentRenderer, settings=settings)
    pandoc_renderer = providers.Factory(PandocRenderer, settings=settings)

    # Test page
    test_page = providers.Factory(
        TestPage,
        rich_text_builder=rich_text_builder,
        pandoc_renderer=pandoc_renderer,
    )
