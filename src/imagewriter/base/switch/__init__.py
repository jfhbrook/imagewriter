"""
Representations of state for both the ImageWriter II's physical DIP switches and its
in-memory software switches.
"""

from imagewriter.base.switch.dip import DIPSwitch, DIPSwitches
from imagewriter.base.switch.software import (
    SoftwareSwitch,
    SoftwareSwitches,
    SoftwareSwitchLanguage,
)

__all__ = [
    "DIPSwitch",
    "DIPSwitches",
    "SoftwareSwitch",
    "SoftwareSwitchLanguage",
    "SoftwareSwitches",
]
