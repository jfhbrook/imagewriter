from collections.abc import Container
from enum import Enum
from typing import Protocol, Self


class SwitchProtocol(Protocol):
    @property
    def switches(self: Self) -> Container[Enum]: ...


def format_switch(switches: SwitchProtocol, switch: Enum) -> str:
    if switch in switches.switches:
        return f"{switch.value}=ON"
    else:
        return f"{switch.value}=OFF"


def format_switches(cls: type[Enum], switches: SwitchProtocol) -> list[str]:
    return [format_switch(switches, sw) for sw in list(cls)]
