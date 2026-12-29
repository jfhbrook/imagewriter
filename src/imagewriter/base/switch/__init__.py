"""
Representations of state for both the ImageWriter II's physical DIP switches and its
in-memory software switches.
"""

from imagewriter.base.switch.dip import DIP_SWITCH_DESCRIPTIONS, DIPSwitch, DIPSwitches
from imagewriter.base.switch.software import (
    SoftwareSwitch,
    SoftwareSwitches,
    SoftwareSwitchLanguage,
)

__all__ = [
    "DIP_SWITCH_DESCRIPTIONS",
    "DIPSwitch",
    "DIPSwitches",
    "SoftwareSwitch",
    "SoftwareSwitchLanguage",
    "SoftwareSwitches",
]
