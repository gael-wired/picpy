from picpy.operations.image_operations import (
    false_color_rgb,
    false_color_temperature,
    flip_horizontal,
    flip_vertical,
    histogram_equalization,
    rotate_90,
)
from picpy.operations.pixel_operations import (
    add_noise,
    brightness,
    contrast,
    convert_gray_scale,
    exponential,
    inverse,
    logarithmic,
    power,
)
from picpy.views.tools.toolbox import Tool

_TOOLS: list[Tool] = [
    Tool(action="undo", description="Deshacer", icon_name="undo"),
    Tool(
        action="histogram",
        description="Muestra el histograma de la imagen",
        icon_name="chart-histogram",
    ),
    Tool(
        action="brightness",
        description="Aumenta el brillo",
        operation=brightness,
        icon_name="brightness-7",
        args=(
            (
                "Brillo (valor por defecto: 0%)",
                float,
            ),
        ),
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
        args=(
            ("Factor gamma (valor por defecto: 0%)", float),
            ("Desplazamiento beta (valor por defecto: 0%)", float),
        ),
    ),
    Tool(
        action="logarithmic",
        description="Edición logarítmica",
        operation=logarithmic,
        icon_name="math-log",
        args=(("Constante c (valor por defecto: 0%)", float),),
    ),
    Tool(
        action="power",
        description="Edición de potencia",
        operation=power,
        icon_name="format-superscript",
        args=(
            ("Exponente (valor por defecto: 0%)", float),
            ("Constante c (valor por defecto: 0%)", float),
        ),
    ),
    Tool(
        action="exponential",
        description="Edición exponencial",
        operation=exponential,
        icon_name="exponent",
        args=(("Constante c (valor por defecto: 0%)", float),),
    ),
    Tool(
        action="rotate_90",
        description="Rota la imagen 90 grados",
        operation=rotate_90,
        icon_name="file-rotate-right",
    ),
    Tool(
        action="flip_horizontal",
        description="Voltea la imagen horizontalmente",
        operation=flip_horizontal,
        icon_name="flip-horizontal",
    ),
    Tool(
        action="flip_vertical",
        description="Voltea la imagen verticalmente",
        operation=flip_vertical,
        icon_name="flip-vertical",
    ),
    Tool(
        action="convert_gray_scale",
        description="Convierte la imagen en escala de grises",
        operation=convert_gray_scale,
        icon_name="invert-colors-off",
    ),
    Tool(
        action="histogram_equalization",
        description="Ecualiza el histograma de la imagen",
        operation=histogram_equalization,
        icon_name="chart-histogram",
    ),
    Tool(
        action="false_color_temperature",
        description="Convierte la imagen en color de temperatura",
        operation=false_color_temperature,
        icon_name="thermometer",
    ),
    Tool(
        action="false_color_rgb",
        description="Convierte la imagen en color falso RGB",
        operation=false_color_rgb,
        icon_name="palette",
    ),
    Tool(
        action="add_noise",
        description="Añade ruido a la imagen",
        operation=add_noise,
        icon_name="grain",
        args=(
            ("Media del ruido (valor por defecto: 0%)", float),
            ("Desviación estándar (valor por defecto: 0%)", float),
        ),
    ),
]

TOOLS = {tool.action: tool for tool in _TOOLS}
