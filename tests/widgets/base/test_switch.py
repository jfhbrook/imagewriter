from imagewriter.base.switch import DIPSwitch, DIPSwitches
from imagewriter.client import Client
from imagewriter.widgets.base.switch import DIPSwitchesWidget


def test_dip_switches(client: Client, dip_switches: DIPSwitches) -> None:
    widget = DIPSwitchesWidget(client)

    def assert_matches() -> None:
        for w in widget.switches.values():
            assert w.value == (w.switch in dip_switches)

    assert widget.setting == dip_switches
    assert_matches()

    assert DIPSwitch.FORM_LENGTH not in dip_switches

    dip_switches = dip_switches.add(DIPSwitch.FORM_LENGTH)

    widget.switches[DIPSwitch.FORM_LENGTH].value = True

    assert_matches()

    assert DIPSwitch.PERFORATION_SKIP not in dip_switches

    dip_switches = dip_switches.add(DIPSwitch.PERFORATION_SKIP)

    widget.setting = dip_switches

    assert widget.setting == dip_switches
    assert_matches()
