from unittest.mock import Mock

from imagewriter.widgets.toolkit import EnabledWidget, YesNoWidget


def test_yes_no() -> None:
    widget = YesNoWidget(value=False)
    mock = Mock()
    widget.on_change = mock

    assert not widget.yes_no
    assert widget.widget.value == "No"

    widget.yes_no = True

    assert widget.yes_no
    assert widget.widget.value == "Yes"

    mock.assert_called_once_with(True)


def test_enabled() -> None:
    widget = EnabledWidget(value=False)
    mock = Mock()
    widget.on_change = mock

    assert not widget.enabled
    assert widget.widget.value == "Disabled"

    widget.enabled = True

    assert widget.enabled
    assert widget.widget.value == "Enabled"

    mock.assert_called_once_with(True)
