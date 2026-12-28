from collections.abc import Callable
from typing import Any, Self

import ipywidgets as widgets  # type: ignore

from imagewriter.base.switch import DIP_SWITCH_DESCRIPTIONS, DIPSwitch, DIPSwitches
from imagewriter.client import Client


class DIPSwitchWidget(widgets.Checkbox):
    def __init__(
        self: Self, client: Client, dip_switch: DIPSwitch, on_change: Callable[[], None]
    ) -> None:
        self.client = client
        self.switch = dip_switch

        super().__init__(
            value=dip_switch in client.config.dip_switches,
            description=self._description(dip_switch),
            disabled=False,
            indent=False,
        )

        def _on_change(change: dict[str, Any]) -> None:
            on_change()

        self.observe(_on_change, names="value")

    def _description(self: Self, switch: DIPSwitch) -> str:
        value = switch.value
        description = DIP_SWITCH_DESCRIPTIONS[switch]

        return f"{value} - {description}"


class DIPSwitchesWidget(widgets.VBox):
    def __init__(self: Self, client: Client) -> None:
        self.client = client

        self._switches = [
            DIPSwitchWidget(client, switch, self._on_change) for switch in DIPSwitch
        ]

        super().__init__(self._switches)

    def _on_change(self: Self) -> None:
        self.client.update_config(dip_switches=self.setting)

    @property
    def switches(self: Self) -> dict[DIPSwitch, DIPSwitchWidget]:
        return {widget.switch: widget for widget in self._switches}

    @property
    def setting(self: Self) -> DIPSwitches:
        switches = {widget.switch for widget in self._switches if widget.value}

        return DIPSwitches(switches)

    @setting.setter
    def setting(self: Self, value: DIPSwitches) -> None:
        for switch in DIPSwitch:
            widget = self.switches[switch]
            widget.value = switch in value
