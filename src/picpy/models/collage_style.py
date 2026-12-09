from dataclasses import dataclass, field

from picpy.models.color import Color


@dataclass
class CollageStyle:
    border_size: tuple[int, int] = field(default_factory=lambda: (50, 50))
    sizing: tuple[int, int] = field(default_factory=lambda: (50, 50))
    collage_size: tuple[int, int] = field(default_factory=lambda: (1920, 1080))
    background_color: Color = field(default_factory=Color)


if __name__ == "__main__":
    color = Color("#3F10B5")
    print(color.get_rgb())
    print(color.get_normalized_rgb())
