from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from picpy.models.image_model import ImageModel
from picpy.views.globals.window import Window

image_path = Path("src/test/images")
lena_path = image_path / "lena64.png"
not_image_path = image_path / "not_image.png"
absolutely_not_image_path = image_path / "absolutely_not_image.txt"


@pytest.fixture()
def model():
    return ImageModel()


@pytest.fixture()
def lena_model():
    image = ImageModel()
    image.load_image(lena_path)
    return image


@pytest.fixture()
def original_image():
    return np.asarray(Image.open(lena_path).convert("RGB"))


@pytest.fixture(scope="session")
def window():
    window = Window()
    yield window
    window.destroy()
