import numpy as np
from numpy.typing import NDArray


def inverse(array: NDArray[np.float32]) -> NDArray[np.float32]:
    result = 1 - array
    return result


def brightness(array: NDArray[np.float32], beta: float) -> NDArray[np.float32]:
    result = array + beta
    return result


def contrast(
    array: NDArray[np.float32], gamma: float, beta: float = 0
) -> NDArray[np.float32]:
    result = array * gamma + beta
    return result


def logarithmic(
    array: NDArray[np.float32], c: float | np.float32
) -> NDArray[np.float32]:
    c = np.float32(c)
    result = c * np.log1p(array)
    return result


def power(
    array: NDArray[np.float32], exp: float, c: float | np.float32 = 0
) -> NDArray[np.float32]:
    c = np.float32(c)
    result = c * np.power(array, exp)
    return result


def exponential(
    array: NDArray[np.float32], c: float | np.float32
) -> NDArray[np.float32]:
    c = np.float32(c)
    result = np.expm1(array / c)
    return result


def convert_gray_scale(array: NDArray[np.float32]) -> NDArray[np.float32]:
    if array.ndim == 2:
        return np.copy(array)
    weights = np.array([0.299, 0.587, 0.114], dtype=np.float32)
    result = np.sum(array * weights, axis=-1, keepdims=True)
    return np.repeat(result, array.shape[-1], axis=-1)


def add_noise(
    array: NDArray[np.float32],
    mean: float = 0.0,
    std: float = 0.0,
) -> NDArray[np.float32]:
    if std < 0:
        raise ValueError("La desviación estándar no puede ser negativa")

    noise = np.random.normal(
        loc=np.float32(mean),
        scale=np.float32(std),
        size=array.shape,
    ).astype(np.float32)
    return np.clip(array + noise, 0.0, 1.0).astype(np.float32)
