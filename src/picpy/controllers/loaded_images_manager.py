from collections.abc import Callable
from tkinter import Misc
from typing import Literal

from picpy.models.image_model import ImageModel
from picpy.views.globals.open_image import load_images_from_dialog

actions = Literal["shift_up"], Literal["delete"], Literal["shift_down"]


class LoadedImagesManager:
    def __init__(self, models: list[ImageModel]) -> None:
        self.models = models
        self._listeners: list[Callable[[], None]] = []

    def add_listener(self, listener: Callable[[], None]) -> None:
        self._listeners.append(listener)

    def add_images(self, images: list[ImageModel]) -> None:
        if not images:
            return
        self.models.extend(images)
        self._notify_listeners()

    def add_images_from_dialog(self, parent: Misc) -> None:
        self.add_images(load_images_from_dialog(parent))

    def on_delete(self, index: int) -> None:
        self.models.pop(index)
        self._notify_listeners()

    def on_shift_up(self, index: int) -> None:
        if index <= 0 or index >= len(self.models):
            return
        self.models[index - 1], self.models[index] = (
            self.models[index],
            self.models[index - 1],
        )
        self._notify_listeners()

    def on_shift_down(self, index: int) -> None:
        if index < 0 or index >= len(self.models) - 1:
            return
        self.models[index], self.models[index + 1] = (
            self.models[index + 1],
            self.models[index],
        )
        self._notify_listeners()

    def _notify_listeners(self) -> None:
        for listener in self._listeners:
            listener()
