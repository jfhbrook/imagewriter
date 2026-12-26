from imagewriter.client import Client
from imagewriter.widgets.config.motion import (
    AutoLFAfterCRWidget,
    CRInsertionWidget,
    LFWhenLineFullWidget,
    PerforationSkipWidget,
)

# def test_line_spacing(client: Client) -> None:
#     widget = LineSpacingWidget(client)
#


def test_lf_when_line_full(client: Client) -> None:
    widget = LFWhenLineFullWidget(client)

    assert client.config.lf_when_line_full
    assert widget.setting
    assert widget.widget.value == "Yes"

    widget.setting = False

    assert not client.config.lf_when_line_full
    assert not widget.setting
    assert widget.widget.value == "No"


def test_auto_lf_after_cr(client: Client) -> None:
    widget = AutoLFAfterCRWidget(client)

    assert not client.config.auto_lf_after_cr
    assert not widget.setting
    assert widget.widget.value == "No"

    widget.setting = True

    assert client.config.auto_lf_after_cr
    assert widget.setting
    assert widget.widget.value == "Yes"


def test_cr_insertion(client: Client) -> None:
    widget = CRInsertionWidget(client)

    assert not client.config.cr_insertion
    assert not widget.setting
    assert widget.widget.value == "No"

    widget.setting = True

    assert client.config.cr_insertion
    assert widget.setting
    assert widget.widget.value == "Yes"


def test_perforation_skip(client: Client) -> None:
    widget = PerforationSkipWidget(client)

    assert client.config.perforation_skip
    assert widget.setting
    assert widget.widget.value == "Yes"

    widget.setting = False

    assert not client.config.perforation_skip
    assert not widget.setting
    assert widget.widget.value == "No"
