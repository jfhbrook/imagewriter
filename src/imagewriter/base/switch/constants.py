from imagewriter.base.character import Language
from imagewriter.base.pitch import Pitch
from imagewriter.serial import BaudRate

LANGUAGE_LOOKUP = {
    0b000: Language.AMERICAN,
    0b100: Language.ITALIAN,
    0b010: Language.DANISH,
    0b110: Language.BRITISH,
    0b001: Language.GERMAN,
    0b101: Language.SWEDISH,
    0b011: Language.FRENCH,
    0b111: Language.SPANISH,
}

BAUD_RATE_LOOKUP: dict[int, BaudRate] = {
    0b00: 300,
    0b10: 1200,
    0b01: 2400,
    0b11: 9600,
}

PITCH_LOOKUP = {
    0b00: Pitch.PICA,
    0b10: Pitch.ELITE,
    0b01: Pitch.ULTRACONDENSED,
    0b11: Pitch.ELITE_PROPORTIONAL,
}
