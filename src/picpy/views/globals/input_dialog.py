from tkinter import Misc
from typing import Literal

from ttkbootstrap import Querybox

from picpy.models.color import Color
from picpy.utils.logger import logger

InputType = type[str] | type[int] | type[float] | Literal["color", "positive_int"]
InputValue = str | int | float | Color


def ask_input(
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
    if value_type in ("nonnegative_int", "positive_int"):
        return Querybox.get_integer(
            prompt=f"{prompt} (Entero positivo)",
            title=title,
            initialvalue=0,
            minvalue=0,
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
            minvalue=-1000,
            maxvalue=1000,
            parent=parent,
        )
        if value is None:
            return None
        return value / 100
    if value_type == "color":
        input_color = Querybox.get_color(
            title=title,
            prompt=prompt,
            parent=parent,
        )
        logger.debug(f"{input_color=}")
        if not input_color:
            return None
        return Color(hex_code=input_color.hex)
    raise TypeError(f"Tipo de entrada no soportado: {value_type!r}")
