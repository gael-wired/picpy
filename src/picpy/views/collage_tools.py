from picpy.models.collage_style import CollageStyle
from picpy.operations.collage_operations import (
    set_collage_background_color,
    set_collage_padding_size,
    set_collage_size,
    set_image_padding_size,
)
from picpy.views.tools.toolbox import Tool


def _set_collage_padding(style: CollageStyle, horizontal: int, vertical: int) -> None:
    set_collage_padding_size(style, (horizontal, vertical))


def _set_image_padding(style: CollageStyle, horizontal: int, vertical: int) -> None:
    set_image_padding_size(style, (horizontal, vertical))


def _set_collage_size(style: CollageStyle, width: int, height: int) -> None:
    set_collage_size(style, (width, height))


_TOOLS: list[Tool] = [
    Tool(
        action="change-color",
        description="Cambia el color de fondo",
        icon_name="format-color-fill",
        args=(
            (
                "Selecciona el color de fondo",
                "color",
            ),
        ),
        operation=set_collage_background_color,
    ),
    Tool(
        action="collage-padding",
        description="Cambia el margen del collage",
        icon_name="border-all-variant",
        args=(
            ("Margen horizontal (px)", "positive_int"),
            ("Margen vertical (px)", "positive_int"),
        ),
        operation=_set_collage_padding,
    ),
    Tool(
        action="image-padding",
        description="Cambia el espacio entre imágenes",
        icon_name="border-inside",
        args=(
            ("Espacio horizontal (px)", "positive_int"),
            ("Espacio vertical (px)", "positive_int"),
        ),
        operation=_set_image_padding,
    ),
    Tool(
        action="collage-size",
        description="Cambia el tamaño del collage",
        icon_name="aspect-ratio",
        args=(
            ("Ancho del collage (px)", "positive_int"),
            ("Alto del collage (px)", "positive_int"),
        ),
        operation=_set_collage_size,
    ),
]

TOOLS = {tool.action: tool for tool in _TOOLS}
