from imagewriter.base.units import Inch
from imagewriter.client import Client
from imagewriter.widgets.config.boundaries import LeftMarginWidget, PageLengthWidget


def test_left_margin(client: Client) -> None:
    widget = LeftMarginWidget(client)

    assert client.config.left_margin == Inch(0)
    assert widget.setting == Inch(0)
    assert widget.widget.distance == Inch(0)

    widget.setting = Inch(1)

    assert client.config.left_margin == Inch(1)
    assert widget.setting == Inch(1)
    assert widget.widget.distance == Inch(1)


def test_page_length_init(client: Client) -> None:
    widget = PageLengthWidget(client)

    assert client.config.page_length == Inch(11)
    assert widget.selector.value == "11 in"
    assert widget.distance.distance == Inch(11)
    assert widget.distance.layout.display == "none"


def test_page_length_12(client: Client) -> None:
    widget = PageLengthWidget(client)

    widget.selector.value = "12 in"

    assert client.config.page_length == Inch(12)
    assert widget.distance.distance == Inch(12)
    assert widget.distance.layout.display == "none"


def test_page_length_custom(client: Client) -> None:
    widget = PageLengthWidget(client)

    widget.selector.value = "Custom"

    assert client.config.page_length == Inch(11)
    assert widget.distance.distance == Inch(11)
    assert widget.distance.layout.display == "flex"

    widget.distance.distance = Inch(14)

    assert client.config.page_length == Inch(14)
    assert widget.setting == Inch(14)
