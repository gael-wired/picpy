from picpy.views.tools.toolbox import Tool

TOOLS: list[Tool] = [
    Tool(
        action="brightness",
        description="Aumenta el brillo",
        icon_name="brightness-7",
        args=(float,),
    ),
    Tool(
        action="inverse",
        description="Inverso de colores de la imagen",
        icon_name="invert-colors",
    ),
    Tool(
        action="contrast",
        description="Contraste",
        icon_name="contrast-box",
        args=(float, float),
    ),
    Tool(
        action="logarithmic",
        description="Edición logarítmica",
        icon_name="math-log",
        args=(float,),
    ),
    Tool(
        action="power",
        description="Edición de potencia",
        icon_name="format-superscript",
        args=(float, float),
    ),
    Tool(
        action="exponential",
        description="Edición exponencial",
        icon_name="exponent",
        args=(float,),
    ),
]
