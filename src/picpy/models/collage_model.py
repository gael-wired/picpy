from collections.abc import Callable, Iterator
from dataclasses import dataclass, field

from PIL import Image, ImageOps, ImageTk

from picpy.models.collage_layouts import ONE, Cell, Node, count_cells
from picpy.models.collage_style import CollageStyle
from picpy.models.image_model import ImageModel
from picpy.utils.logger import logger


@dataclass
class CollageModel:
    style: CollageStyle = field(default_factory=CollageStyle)
    _layout: Node = field(default=ONE)
    _images: list[ImageModel] = field(default_factory=list)
    _listeners: list[Callable[[], None]] = field(default_factory=list)
    _canvas: Image.Image = field(init=False)

    def __post_init__(self) -> None:
        self.add_listener(listener=lambda: logger.debug("Modificación en CollageModel"))
        self._clean_canvas()

    @property
    def layout(self) -> Node:
        return self._layout

    @layout.setter
    def layout(self, value: Node) -> None:
        self._notify_listeners()
        self._layout = value

    @property
    def images(self) -> list[ImageModel]:
        return self._images

    @images.setter
    def images(self, value: list[ImageModel]) -> None:
        self._notify_listeners()
        self._images = value

    @property
    def canvas(self) -> Image.Image:
        return self._canvas

    def add_listener(self, listener: Callable[[], None]) -> None:
        self._listeners.append(listener)

    def _notify_listeners(self) -> None:
        for listener in self._listeners:
            listener()

    def _clean_canvas(self) -> None:
        self._canvas = Image.new(
            mode="RGB",
            size=self.style.collage_size,
            color=self.style.background_color.get_rgb(),
        )

    @logger.catch
    def compose(self) -> None:
        expected_images = count_cells(node=self._layout)
        current_images = len(self._images)

        if current_images < expected_images:
            raise ValueError(
                f"La plantilla necesita {expected_images} imagen y solo se proporcionaron {current_images} imágenes"
            )
        elif current_images > expected_images:
            logger.warning(
                f"La plantilla necesita {expected_images} imágenes y se proporcionaron {current_images} imágenes por lo que se ignorará el resto de imágenes"
            )
        self._clean_canvas()

        images: Iterator[ImageModel] = iter(self._images)

        width, height = self.style.collage_size
        border_width, border_height = self.style.collage_padding

        size = (width - border_width * 2, height - border_height * 2)
        offset = (border_width, border_height)

        self._place(self._layout, size, offset, images)

    @logger.catch
    def _place(
        self,
        layout: Node,
        size: tuple[int, int],
        offset: tuple[int, int],
        images: Iterator[ImageModel],
    ):
        if isinstance(layout, Cell):
            photo = next(images).get_current_as_pil()
            if photo is None:
                raise ValueError(
                    "Se esperaba que el modelo de imagen tuviera contenido"
                )
            logger.debug(f"Colocando imagen en collage {size=} {offset=}")
            self.canvas.paste(im=ImageOps.fit(image=photo, size=size), box=offset)
            return

        child_count = len(layout.children)
        borders = child_count - 1
        usable_size: tuple[int, int]
        children_size: tuple[int, int]

        if layout.axis == "h":
            usable_size = (size[0] - borders * self.style.image_padding[0], size[1])
            children_size = (usable_size[0] // child_count, usable_size[1])
            step = (children_size[0] + self.style.image_padding[0], 0)

        else:  # ? axis == "v"
            usable_size = (size[0], size[1] - borders * self.style.image_padding[1])
            children_size = (usable_size[0], usable_size[1] // child_count)
            step = (0, children_size[1] + self.style.image_padding[1])

        for i, child_layout in enumerate(layout.children):
            child_offset = (offset[0] + i * step[0], offset[1] + i * step[1])
            self._place(child_layout, children_size, child_offset, images)

    def get_canvas_as_tk(self):
        image_tk = ImageTk.PhotoImage(self._canvas)
        return image_tk


if __name__ == "__main__":
    import ttkbootstrap as ttk
    from ttkbootstrap import constants as c

    from picpy.models.collage_layouts import (
        ONE,
        TREE_SIDE,
    )
    from picpy.utils.config import config
    from picpy.views.globals.window import Window

    lena_path: str = config["test"]["test_image"]

    models = [ImageModel() for i in range(5)]
    [model.load_image(lena_path) for model in models]

    collage = CollageModel()
    collage.style.collage_size = (720, 480)
    collage.images = models
    collage.layout = TREE_SIDE

    collage.compose()
    window = Window()
    canvas = ttk.Canvas(master=window)
    image = collage.get_canvas_as_tk()
    canvas.create_image(0, 0, image=image, anchor=c.NW)
    canvas.pack(fill=c.BOTH, expand=True)

    window.mainloop()
