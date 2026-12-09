from picpy.models.color import Color


def get_magnitude(
    kelvin: int, min_kelvin: int = 1_000, max_kelvin: int = 11_200
) -> float:

    return float((kelvin - min_kelvin) / (max_kelvin - min_kelvin))


# Valores extraídos de https://wutools.com/color/color-temperature-converter
temperature_colors: dict[float, tuple[float, float, float]] = {
    get_magnitude(1_000): Color(hex_code="#FF4400").get_normalized_rgb(),
    get_magnitude(1_500): Color(hex_code="#FF6C00").get_normalized_rgb(),
    get_magnitude(2_000): Color(hex_code="#FF890E").get_normalized_rgb(),
    get_magnitude(3_000): Color(hex_code="#FFB16E").get_normalized_rgb(),
    get_magnitude(4_000): Color(hex_code="#FFCEA6").get_normalized_rgb(),
    # Máxima luminancia según la fuente
    get_magnitude(6_600): Color(hex_code="#FFFFFD").get_normalized_rgb(),
    # Colores inversos
    get_magnitude(8_200): Color(hex_code="#BFD3FF").get_normalized_rgb(),
    get_magnitude(9_200): Color(hex_code="#A6C4FF").get_normalized_rgb(),
    get_magnitude(10_200): Color(hex_code="#8FB4FF").get_normalized_rgb(),
    get_magnitude(10_700): Color(hex_code="#7FA6FF").get_normalized_rgb(),
    get_magnitude(11_200): Color(hex_code="#739AFD").get_normalized_rgb(),
}
