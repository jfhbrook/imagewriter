from typing import Self

ErrorInfo = tuple[str, Exception]


class ConfigValueError(ValueError):
    def __init__(self: Self, errors: list[ErrorInfo]) -> None:
        message = "Unexpected configuration:\n\n"

        for name, error in errors:
            lines = str(error).split("\n")
            first = lines.pop(0)
            rest = "\n".join([f"  {line}" for line in lines])

            message += f"- {name}: {first}\n{rest}\n"

        super().__init__(message)
