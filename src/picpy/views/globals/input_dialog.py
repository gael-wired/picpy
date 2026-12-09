from tkinter import Misc
from typing import Literal

from ttkbootstrap import Querybox

InputType = type[str] | type[int] | type[float] | Literal["color"]
InputValue = str | int | float


def _ask_input(
    parent: Misc,
    value_type: InputType,
    title: str,
    prompt: str,
) -> InputValue | None:
    if value_type is str:
        return Querybox.get_string(
            prompt=f"{prompt} (Texto)",
            title=title,
            initialvalue="",
            parent=parent,
        )
    if value_type is int:
        return Querybox.get_integer(
            prompt=prompt,
            title=f"{prompt} (Entero)",
            initialvalue=0,
            minvalue=-10,
            maxvalue=10,
            parent=parent,
        )
    if value_type is float:
        value = Querybox.get_float(
            prompt=prompt,
            title=f"{prompt} (Porcentaje)",
            initialvalue=0.0,
            minvalue=-10,
            maxvalue=10,
            parent=parent,
        )
        if value:
            return value / 100
        else:
            return None

    if value_type == "color":
        return Querybox.get_color(
            title=title,
            prompt=prompt,
            parent=parent,
        )
    raise TypeError(f"Tipo de entrada no soportado: {value_type!r}")
