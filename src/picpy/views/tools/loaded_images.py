from collections.abc import Callable
from tkinter import Misc

import ttkbootstrap as ttk
from ttkbootstrap import constants as c

from picpy.models.image_model import ImageModel
from picpy.utils.logger import logger
from picpy.views.globals.tk_loaded_image import TkLoadedImage


class LoadedImages(ttk.Frame):
    def __init__(
        self,
        master: Misc,
        padding: int = 2,
        loaded_images: list[ImageModel] | None = None,
        on_delete: Callable[[int], None] | None = None,
        on_shift_up: Callable[[int], None] | None = None,
        on_shift_down: Callable[[int], None] | None = None,
        **kwargs,
    ):
        super().__init__(master, padding=padding, **kwargs)
        self.loaded_images: list[ImageModel] = loaded_images or []
        self.on_delete = on_delete
        self.on_shift_up = on_shift_up
        self.on_shift_down = on_shift_down
        self._tk_images: list[TkLoadedImage] = []
        self._listeners: list[Callable[[int], None]] = []
        self.load_button: ttk.Button
        self.scrollable: ttk.ScrolledFrame
        self._build_ui()
        self.refresh()

    def add_listener(self, listener: Callable[[int], None]) -> None:
        self._listeners.append(listener)

    def _notify_listeners(self, index: int):
        for listener in self._listeners:
            logger.debug(f"Llamando listener {listener.__name__}({index})")
            listener(index)

    def set_on_load_image(self, callback: Callable[[], None]) -> None:
        self.load_button.configure(command=callback)

    def set_images(self, images: list[ImageModel]) -> None:
        self.loaded_images = images
        self.refresh()

    def refresh(self) -> None:
        for child in self.scrollable.winfo_children():
            child.destroy()
        self._tk_images.clear()

        if not self.loaded_images:
            logger.debug("No hay imágenes cargadas en LoadedImages")
            ttk.Label(self.scrollable, text="No hay imágenes disponibles").pack()
            return

        for index, image in enumerate(self.loaded_images):

            def on_click(_event: Callable, image_index: int = index) -> None:
                self._notify_listeners(image_index)

            tk_image = TkLoadedImage(
                master=self.scrollable,
                model=image,
                on_click=on_click,
                fit_to_container=False,
                index=index,
                on_delete=lambda image_index: self._run_image_action(
                    self.on_delete, image_index
                ),
                on_request_shift_up=lambda image_index: self._run_image_action(
                    self.on_shift_up, image_index
                ),
                on_request_shift_down=lambda image_index: self._run_image_action(
                    self.on_shift_down, image_index
                ),
            )
            tk_image.pack(fill=c.X, pady=2)
            self._tk_images.append(tk_image)

    @logger.catch
    def _build_ui(self) -> None:
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=1)

        self.load_button = ttk.Button(self, text="Cargar imagen", bootstyle=c.PRIMARY)
        self.load_button.grid(row=0, column=0, sticky=c.EW, padx=2, pady=(0, 4))

        self.scrollable = ttk.ScrolledFrame(self, auto_hide=False)
        self.scrollable.grid(row=1, column=0, sticky=c.NSEW)

    def _run_image_action(
        self, action: Callable[[int], None] | None, index: int
    ) -> None:
        if action is None:
            return
        action(index)
        self.refresh()


if __name__ == "__main__":
    from picpy.utils.config import config
    from picpy.views.globals.window import Window

    def load_model() -> ImageModel:
        model = ImageModel()
        model.load_image(config["test"]["test_image"])
        return model

    window = Window()
    loaded_images = LoadedImages(window, loaded_images=[load_model() for _ in range(5)])
    loaded_images.set_on_load_image(lambda: print("cargar imagen"))
    loaded_images.pack(fill=c.BOTH, expand=True)
    window.mainloop()
