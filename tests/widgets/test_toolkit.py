from typing import Any, cast
from unittest.mock import Mock

from imagewriter.widgets.toolkit import EnabledWidget, YesNoWidget


def test_yes_no() -> None:
    widget = YesNoWidget(value=False)
    mock = Mock()
    cast(Any, widget).on_change = mock

    assert not widget.setting
    assert widget.widget.value == "No"

    widget.setting = True

    assert widget.setting
    assert widget.widget.value == "Yes"

    mock.assert_called_once_with(True)


def test_enabled() -> None:
    widget = EnabledWidget(value=False)
    mock = Mock()
    cast(Any, widget).on_change = mock

    assert not widget.setting
    assert widget.widget.value == "Disabled"

    widget.setting = True

    assert widget.setting
    assert widget.widget.value == "Enabled"

    mock.assert_called_once_with(True)
