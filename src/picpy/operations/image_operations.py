import numpy as np
from numpy.typing import NDArray

from picpy.operations.pixel_operations import convert_gray_scale
from picpy.utils.temperature_colors import temperature_colors


def get_histogram(channel: NDArray[np.float32]) -> NDArray[np.int64]:
    levels = np.rint(np.clip(channel, 0.0, 1.0) * 255).astype(np.uint8)
    return np.bincount(levels.ravel(), minlength=256)


def histogram_equalization(array: NDArray[np.float32]) -> NDArray[np.float32]:
    luminance = array if array.ndim == 2 else convert_gray_scale(array)[..., 0]
    levels = np.rint(np.clip(luminance, 0.0, 1.0) * 255).astype(np.uint8)
    cumulative_distribution = get_histogram(luminance).cumsum()
    minimum_distribution = cumulative_distribution[cumulative_distribution > 0][0]
    distribution_range = cumulative_distribution[-1] - minimum_distribution

    if distribution_range == 0:
        return array.copy()

    lookup = np.clip(
        (cumulative_distribution - minimum_distribution) * 255 / distribution_range,
        0,
        255,
    )
    equalized_luminance = lookup[levels].astype(np.float32) / 255

    if array.ndim == 2:
        return equalized_luminance

    result = np.zeros_like(array)
    np.divide(
        array * equalized_luminance[..., np.newaxis],
        luminance[..., np.newaxis],
        out=result,
        where=luminance[..., np.newaxis] > 0,
    )
    return np.clip(result, 0.0, 1.0).astype(np.float32)


def rotate_90(array: NDArray[np.float32]) -> NDArray[np.float32]:
    result = np.rot90(array)
    return result


def flip_horizontal(array: NDArray[np.float32]) -> NDArray[np.float32]:
    result = np.fliplr(array)
    return result


def flip_vertical(array: NDArray[np.float32]) -> NDArray[np.float32]:
    result = np.flipud(array)
    return result


def false_color_rgb(array: NDArray[np.float32]) -> NDArray[np.float32]:
    grayscale = convert_gray_scale(array)
    if grayscale.ndim == 3:
        grayscale = grayscale[..., 0]
    min_value = np.min(grayscale)
    value_range = np.max(grayscale) - min_value

    if value_range == 0:
        return np.zeros((*grayscale.shape, 3), dtype=np.float32)

    value = (grayscale - min_value) / value_range

    red = np.where(value > 0.66, value, 0)
    green = np.where((value > 0.33) & (value <= 0.66), value + 0.33, 0)
    blue = np.where(value <= 0.33, value + 0.66, 0)

    return np.stack((red, green, blue), axis=-1).astype(np.float32)


def false_color_temperature(array: NDArray[np.float32]) -> NDArray[np.float32]:
    grayscale = convert_gray_scale(array)[..., 0]
    min_value = np.min(grayscale)
    value_range = np.max(grayscale) - min_value

    if value_range == 0:
        return np.zeros((*grayscale.shape, 3), dtype=np.float32)

    temperature = (grayscale - min_value) / value_range

    positions = list(temperature_colors.keys())
    red = np.interp(
        temperature, positions, [color[0] for color in temperature_colors.values()]
    )
    green = np.interp(
        temperature, positions, [color[1] for color in temperature_colors.values()]
    )
    blue = np.interp(
        temperature, positions, [color[2] for color in temperature_colors.values()]
    )

    return np.stack((red, green, blue), axis=-1).astype(np.float32)
