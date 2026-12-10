from picpy.operations.filter_operations import (
    apply_box_blur,
    apply_gaussian_blur,
    apply_median_filter,
    apply_outline_filter,
    apply_sharpen,
    sharpen_gaussian_filter,
)
from picpy.views.tools.toolbox import Tool

_IMAGE_FILTERS: list[Tool] = [
    Tool(
        action="sharpen",
        description="'Afila' la imagen",
        operation=apply_sharpen,
        icon_name="shape-rectangle-plus",
    ),
    Tool(
        action="sharpen_gaussian_filter",
        description="'Afila' la imagen mediante la diferencia gaussiana",
        operation=sharpen_gaussian_filter,
        icon_name="shape-rectangle-plus",
    ),
    Tool(
        action="gaussian_blur",
        description="Difumina la imagen con filtro gaussiano",
        operation=apply_gaussian_blur,
        icon_name="blur",
    ),
    Tool(
        action="linear_blur",
        description="Difumina la imagen con filtro lineal",
        operation=apply_box_blur,
        icon_name="blur-linear",
    ),
    Tool(
        action="median_filter",
        description="Reduce ruido impulsivo con filtro de mediana",
        operation=apply_median_filter,
        icon_name="blur",
    ),
    Tool(
        action="outline_image",
        description="Detecta los bordes de la imagen",
        operation=apply_outline_filter,
        icon_name="line-scan",
    ),
]


IMAGE_FILTERS = {image_filter.action: image_filter for image_filter in _IMAGE_FILTERS}
