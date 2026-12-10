import numpy as np
from numpy.typing import NDArray

gaussian_blur_3x3: NDArray[np.float32] = np.array(
    [
        [1, 2, 1],
        [2, 4, 2],
        [1, 2, 1],
    ],
    dtype=np.float32,
) * np.float32(1 / 16)


box_blur_3x3: NDArray[np.float32] = np.array(
    [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1],
    ],
    dtype=np.float32,
) * np.float32(1 / 9)


sharpen_3x3: NDArray[np.float32] = np.array(
    [
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0],
    ],
    dtype=np.float32,
)
outline_3x3: NDArray[np.float32] = np.array(
    [
        [-1, -1, -1],
        [-1, +8, -1],
        [-1, -1, -1],
    ],
    dtype=np.float32,
)


def apply_filter(
    array: NDArray[np.float32],
    kernel: NDArray[np.float32],
) -> NDArray[np.float32]:
    height, width = array.shape[:2]
    kernel_height, kernel_width = kernel.shape

    pad_h = kernel_height // 2
    pad_w = kernel_width // 2
    padded = np.pad(array, ((pad_h, pad_h), (pad_w, pad_w), (0, 0)), mode="edge")

    result = np.zeros_like(array, dtype=np.float32)

    for i in range(kernel_height):
        for j in range(kernel_width):
            shifted = padded[i : i + height, j : j + width, :]
            result += shifted * kernel[i, j]

    return result


def apply_gaussian_blur(array: NDArray[np.float32]) -> NDArray[np.float32]:
    return apply_filter(array, gaussian_blur_3x3)


def apply_box_blur(array: NDArray[np.float32]) -> NDArray[np.float32]:
    return apply_filter(array, box_blur_3x3)


def apply_outline_filter(array: NDArray[np.float32]) -> NDArray[np.float32]:
    return apply_filter(array, outline_3x3)


def apply_median_filter(array: NDArray[np.float32]) -> NDArray[np.float32]:
    padded = np.pad(array, ((1, 1), (1, 1), (0, 0)), mode="edge")
    neighborhoods = np.lib.stride_tricks.sliding_window_view(
        padded,
        window_shape=(3, 3),
        axis=(0, 1),
    )
    result = np.median(neighborhoods, axis=(-2, -1))
    return result.astype(np.float32)


def apply_sharpen(array: NDArray[np.float32]) -> NDArray[np.float32]:
    return apply_filter(array, sharpen_3x3)


def sharpen_gaussian_filter(array: NDArray[np.float32]) -> NDArray[np.float32]:
    gaussian_blur = apply_gaussian_blur(array)
    return 2 * array - gaussian_blur
