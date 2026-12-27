from imagewriter.base.print import PrintCommands
from imagewriter.client import Client
from imagewriter.widgets.config.print import PrintCommandsWidget


def test_print(client: Client) -> None:
    widget = PrintCommandsWidget(client)

    assert client.config.print_commands == PrintCommands.CR_LF_AND_FF
    assert widget.setting == PrintCommands.CR_LF_AND_FF
    assert widget.widget.value == "CR, LF and FF"

    widget.setting = PrintCommands.CR_ONLY

    assert client.config.print_commands == PrintCommands.CR_ONLY
    assert widget.setting == PrintCommands.CR_ONLY
    assert widget.widget.value == "CR Only"
