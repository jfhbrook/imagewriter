"""
Print quality settings for the ImageWriter II. Higher print qualities look better on
the page, but are slower to print and use more ribbon.
"""

from enum import Enum
from typing import Self


class Quality(Enum):
    """
    A Print-Quality Font, as per page 39 of the ImageWriter II Technical
    Reference Manual. There are three font qualities, listed from lowest to highest:

    * draft
    * correspondence
    * near letter quality (or NLQ)

    The default quality is "Draft". This may either be set with the print quality
    button on the printer, or through software.

    Different qualities print at different speeds:

    | Name                      | Print Speed (CPS) |
    |---------------------------|-------------------|
    | Draft                     | 250               |
    | Correspondence            | 180               |
    | Near letter quality (NLQ) |  45               |

    Note that boldface, double-width, half-height, subscript, superscript
    and proportional printing will always print at the Correspondence quality
    setting.
    """

    DRAFT = "1"
    CORRESPONDENCE = "0"
    NEAR_LETTER_QUALITY = "2"

    @classmethod
    def from_label(cls: type[Self], name: str) -> Quality:
        try:
            return {
                "Draft": cls.DRAFT,
                "Correspondence": cls.CORRESPONDENCE,
                "NLQ": cls.NEAR_LETTER_QUALITY,
            }[name]
        except KeyError:
            raise ValueError("Must be one of: Draft, Correspondence, NLQ")

    @property
    def label(self: Self) -> str:
        return {
            self.__class__.DRAFT: "Draft",
            self.__class__.CORRESPONDENCE: "Correspondence",
            self.__class__.NEAR_LETTER_QUALITY: "NLQ",
        }[self]

    @property
    def print_speed(self: Self) -> int:
        """
        Print speed, in characters per second.
        """

        return {
            Quality.NEAR_LETTER_QUALITY: 45,
            Quality.CORRESPONDENCE: 180,
            Quality.DRAFT: 250,
        }[self]
