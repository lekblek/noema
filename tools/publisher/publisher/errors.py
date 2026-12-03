from unicodedata import category

from pydantic import ValidationError


class PublisherError(Exception):
    def __init__(self, message: str, exit_code: int = 2) -> None:
        super().__init__(message)
        self.exit_code = exit_code


def terminal_text(value: str, *, multiline: bool = False) -> str:
    value = value.replace("\r\n", "\n") if multiline else " ".join(value.splitlines())
    return "".join(
        char if (multiline and char == "\n") or category(char) not in {"Cc", "Cf"} else "�"
        for char in value
    )


def validation_message(error: ValidationError) -> str:
    return "\n".join(
        f"{terminal_text('.'.join(map(str, item['loc'])))} : {terminal_text(item['msg'])}"
        for item in error.errors(include_input=False, include_context=False, include_url=False)
    )
