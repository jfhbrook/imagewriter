from dataclasses import Field
from dataclasses import field as base_field
from typing import Any, Self

from imagewriter.config.map import Mapper


class F[T]:
    def __init__(self: Self, field: Field[T]) -> None:
        self.field = field

    @property
    def is_setting(self: Self) -> bool:
        return self.field.metadata.get("is_setting", False)

    @property
    def is_mapped(self: Self) -> bool:
        return self.field.metadata.get("mapper") is not None

    @property
    def mapper(self: Self) -> Mapper[Any, T]:
        return self.field.metadata["mapper"]


def field(**kwargs: Any) -> Field:
    metadata = kwargs.get("metadata", {})

    if "setting" in kwargs:
        metadata["is_setting"] = kwargs.pop("is_setting")

    if "mapper" in kwargs:
        metadata["mapper"] = kwargs.pop("mapper")

    kwargs["metadata"] = metadata

    return base_field(**kwargs)
