from dataclasses import dataclass, field, fields

import pytest

from imagewriter.base.quality import Quality
from imagewriter.config.field_ import F
from imagewriter.config.map import QualityMapper


@dataclass
class Cls:
    setting: bool = field(default=True, metadata={"setting": True})
    mapped: Quality = field(default=Quality.DRAFT, metadata={"mapper": QualityMapper()})
    both: Quality = field(
        default=Quality.DRAFT, metadata={"setting": True, "mapper": QualityMapper()}
    )


FIELDS = {field.name: F(field) for field in fields(Cls)}


def test_setting() -> None:
    f = FIELDS["setting"]

    assert f.is_setting
    assert not f.is_mapped

    with pytest.raises(KeyError):
        f.mapper  # noqa


def test_mapped() -> None:
    f = FIELDS["mapped"]

    assert not f.is_setting
    assert f.is_mapped
    assert f.mapper is not None


def test_both() -> None:
    f = FIELDS["both"]

    assert f.is_setting
    assert f.is_mapped
    assert f.mapper is not None
