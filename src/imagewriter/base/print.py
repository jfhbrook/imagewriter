"""
Print commands, as per page 34 of the ImageWriter II Technical
Reference Manual.

Print commands are character sequences that cause the ImageWriter II to print what's in
its buffer. Typically, a CR will trigger printing. But the ImageWriter II can also be
configured to require both a CR and a LF.
"""

from enum import Enum
from typing import Self


class PrintCommands(Enum):
    """
    Settings for valid print commands.
    """

    CR_ONLY = False
    CR_LF_AND_FF = True

    @classmethod
    def from_labels(cls: type[Self], names: list[str]) -> PrintCommands:
        names = [name.lower() for name in names]

        try:
            assert "cr" in names

            if "lf" in names:
                assert "ff" in names
                return cls.CR_LF_AND_FF

            assert len(names) == 1

            return cls.CR_ONLY
        except AssertionError:
            raise ValueError('Value must either be ["cr"] or ["cr", "lf", "ff"]')

    @property
    def labels(self: Self) -> list[str]:
        if self == PrintCommands.CR_ONLY:
            return ["cr"]
        return ["cr", "lf", "ff"]
