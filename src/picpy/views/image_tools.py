from picpy.operations.pixel_operations import (
    brightness,
    contrast,
    exponential,
    inverse,
    logarithmic,
    power,
)
from picpy.views.tools.toolbox import Tool

_TOOLS: list[Tool] = [
    Tool(action="undo", description="Deshacer", icon_name="undo"),
    Tool(
        action="brightness",
        description="Aumenta el brillo",
        operation=brightness,
        icon_name="brightness-7",
        args=(float,),
    ),
    Tool(
        action="inverse",
        description="Inverso de colores de la imagen",
        operation=inverse,
        icon_name="invert-colors",
    ),
    Tool(
        action="contrast",
        description="Contraste",
        operation=contrast,
        icon_name="contrast-box",
        args=(float,),
    ),
    Tool(
        action="logarithmic",
        description="Edición logarítmica",
        operation=logarithmic,
        icon_name="math-log",
        args=(float,),
    ),
    Tool(
        action="power",
        description="Edición de potencia",
        operation=power,
        icon_name="format-superscript",
        args=(float,),
    ),
    Tool(
        action="exponential",
        description="Edición exponencial",
        operation=exponential,
        icon_name="exponent",
        args=(float,),
    ),
]

TOOLS = {tool.action: tool for tool in _TOOLS}
