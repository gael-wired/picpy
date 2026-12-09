from dataclasses import dataclass


@dataclass(frozen=True)
class Color:
    hex_code: str = "#FFFFFF"

    def get_rgb(self) -> tuple[int, int, int]:
        value = self.hex_code.removeprefix("#")
        red = int(value[0:2], 16)
        green = int(value[2:4], 16)
        blue = int(value[4:6], 16)
        return red, green, blue

    def get_normalized_rgb(self) -> tuple[float, float, float]:
        red, green, blue = self.get_rgb()
        return red / 255, green / 255, blue / 255
