from dataclasses import dataclass, field
from typing import Tuple


@dataclass
class CollageStyle:
    border_size: Tuple[int, int] = field(default_factory=lambda: (50, 50))
    sizing: Tuple[int, int] = field(default_factory=lambda: (50, 50))
    collage_size: Tuple[int, int] = field(default_factory=lambda: (1920, 1080))
    background_color: str = field(default="#FFFFFF")

    def get_background_color(self) -> Tuple[int, int, int]:
        color_hex = self.background_color.removeprefix("#")

        red = int(color_hex[0:2], 16)
        green = int(color_hex[2:4], 16)
        blue = int(color_hex[4:6], 16)

        return (red, green, blue)

    def get_normalized_background_color(self) -> Tuple[float, float, float]:
        def normalize(uint: int) -> float: return uint/255

        red, green, blue = map(normalize, self.get_background_color())
        return (red, green, blue)


if __name__ == "__main__":
    collage_model = CollageStyle(background_color="#3F10B5")
    print(collage_model.get_background_color())
    print(collage_model.get_normalized_background_color())
