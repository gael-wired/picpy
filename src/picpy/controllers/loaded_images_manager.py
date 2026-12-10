from typing import Literal

from picpy.models.image_model import ImageModel

actions = Literal["shift_up"], Literal["delete"], Literal["shift_down"]


class LoadedImagesManager:
    def __init__(self, models: list[ImageModel]) -> None:
        self.models = models

    def on_delete(self, index: int) -> None:
        self.models.pop(index)

    def on_shift_up(self, index: int) -> None:
        if index <= 0 or index >= len(self.models):
            return
        self.models[index - 1], self.models[index] = (
            self.models[index],
            self.models[index - 1],
        )

    def on_shift_down(self, index: int) -> None:
        if index < 0 or index >= len(self.models) - 1:
            return
        self.models[index], self.models[index + 1] = (
            self.models[index + 1],
            self.models[index],
        )
