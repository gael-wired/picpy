from picpy.models.collage_style import CollageStyle
from picpy.models.color import Color


def set_collage_background_color(style: CollageStyle, color: Color) -> None:
    style.background_color = color


def set_collage_padding_size(style: CollageStyle, padding: tuple[int, int]) -> None:
    style.collage_padding = padding


def set_image_padding_size(style: CollageStyle, padding: tuple[int, int]) -> None:
    style.image_padding = padding


def set_collage_size(style: CollageStyle, size: tuple[int, int]) -> None:
    style.collage_size = size
