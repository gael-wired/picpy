from collections.abc import Callable
from tkinter import Misc

import ttkbootstrap as ttk
from ttkbootstrap import constants as c

from picpy.models.ImageModel import ImageModel
from picpy.utils.logger import logger
from picpy.views.globals.tk_image import TkImage


class LoadedImages(ttk.Frame):
    def __init__(
        self,
        master: Misc,
        padding: int = 2,
        loaded_images: list[ImageModel] | None = None,
        **kwargs,
    ):
        super().__init__(master, padding=padding, **kwargs)
        self.loaded_images: list[ImageModel] = loaded_images or []
        self._tk_images: list[TkImage] = []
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

            tk_image = TkImage(
                self.scrollable,
                image,
                on_click=on_click,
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
        self.scrollable.bind("<Configure>", self._resize_images, add="+")

    def _resize_images(self, event) -> None:
        for tk_image in self._tk_images:
            tk_image.image_size = (event.width, None)
            tk_image._display_image()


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
