from collections.abc import Callable
from tkinter import Misc
from typing import Any

import ttkbootstrap as ttk
import ttkbootstrap.constants as c
from PIL import Image, ImageTk

from picpy.models.image_model import ImageModel
from picpy.utils.config import config
from picpy.utils.logger import logger


class TkImage(ttk.Canvas):
    def __init__(
        self,
        master: Misc,
        model: ImageModel | None = None,
        on_click: Callable[[Any], None] | None = None,
        fit_to_container: bool = True,
        **kwargs: Any,
    ) -> None:
        super().__init__(master, **kwargs)

        self.fit_to_container = fit_to_container
        self.image_size: tuple[int | None, int | None] = (None, None)
        self.model = model or ImageModel()
        self._image: Image.Image | None = None
        self.model.add_listener(listener=self._update_image)
        self._on_click = on_click

        self.photo: ImageTk.PhotoImage | None = self.model.get_current_as_tk()

        self._build_ui()

    @logger.catch
    def _build_ui(self) -> None:
        self._update_image()
        self.bind("<Button-1>", self._on_click)
        self.bind("<Configure>", self._on_resize, add="+")

    def _on_resize(self, event: Any) -> None:
        target_size = (
            (event.width, event.height)
            if self.fit_to_container
            else (event.width, None)
        )
        if (
            event.width <= 0
            or (self.fit_to_container and event.height <= 0)
            or target_size == self.image_size
        ):
            return
        self.image_size = target_size
        self._display_image()

    def _display_image(self) -> None:
        image = (
            self._image
            if self._image is not None
            else self.model.get_current_as_pil()
        )
        if image is None:
            logger.warning("No hay ninguna imagen disponible")
            return
        scale = self._scale_for(image.size)
        if scale != 1:
            image = image.resize(
                size=(round(image.width * scale), round(number=image.height * scale))
            )

        self.photo = ImageTk.PhotoImage(image)
        if not self.fit_to_container:
            self.configure(height=image.height)
        self.delete("all")
        target_width, target_height = self.image_size
        x = max((target_width - image.width) // 2, 0) if target_width else 0
        y = max((target_height - image.height) // 2, 0) if target_height else 0
        self.create_image(x, y, image=self.photo, anchor=c.NW)

    def _scale_for(self, image_size: tuple[int, int]) -> float:
        ratios = [
            target / current
            for target, current in zip(self.image_size, image_size)
            if target is not None
        ]
        return min(ratios, default=1.0)

    def _update_image(self) -> None:
        self._display_image()

    def set_image(self, image: Image.Image) -> None:
        self._image = image
        self._update_image()

    def clear_image(self) -> None:
        self._image = None
        self.delete("all")
        self.photo = None

    def set_model(self, model: ImageModel) -> None:
        self._image = None
        if model is self.model:
            self._update_image()
            return

        self.model.remove_listener(self._update_image)
        self.model = model
        self.model.add_listener(listener=self._update_image)
        self._update_image()

    def destroy(self) -> None:
        self.model.remove_listener(self._update_image)
        super().destroy()


if __name__ == "__main__":
    from picpy.operations.pixel_operations import contrast
    from picpy.views.globals.window import Window

    window = Window()

    model = ImageModel()
    model.load_image(config["test"]["test_image"])

    def on_click(event: Any) -> None:
        if model.current_array is not None:
            model.apply_operation(lambda array: contrast(array, gamma=1.1, beta=0.1))

    tk_image = TkImage(window, model, on_click)
    tk_image.pack(fill=c.BOTH, expand=True)

    window.mainloop()
