from __future__ import annotations
from typing import TYPE_CHECKING, Callable
if TYPE_CHECKING:
    from typing_extensions import LiteralString
else:
    LiteralString = str

def toggle_text_generator(format_string: LiteralString) -> Callable[[bool], str]:

    def notification_fn(is_on: bool):
        return format_string.format("on" if is_on else "off")

    return notification_fn
