from collections.abc import Callable
from typing import Any

from ttkbootstrap import Messagebox

from picpy.controllers.loaded_images_manager import LoadedImagesManager
from picpy.models.collage_layouts import count_cells
from picpy.models.collage_model import CollageModel
from picpy.models.color import Color
from picpy.models.image_model import ImageModel
from picpy.utils.logger import logger
from picpy.views.edit_collage_view import EditCollageView
from picpy.views.globals.input_dialog import ask_input
from picpy.views.globals.save_image import save_image_from_dialog


class CollageEditController:
    def __init__(
        self,
        edit_collage_view: EditCollageView,
        collage_model: CollageModel,
        models: list[ImageModel],
        loaded_images_manager: LoadedImagesManager,
        set_current_model: Callable[[ImageModel], None],
    ) -> None:
        self.view = edit_collage_view
        self.collage_model = collage_model
        self.loaded_images_manager: LoadedImagesManager = loaded_images_manager
        self.models = models
        self.loaded_images_manager.add_listener(self._refresh_view)
        self.set_current_model = set_current_model
        self._bind_events()
        self._refresh_view()

    def open_images(self) -> None:
        self.loaded_images_manager.add_images_from_dialog(self.view)

    def _refresh_view(self) -> None:
        self.view.loaded_images.set_images(images=self.models)
        self._refresh_display()

    def _bind_events(self) -> None:
        self.view.set_on_load_image(callback=self.open_images)
        self.view.set_on_save_image(self.save_collage)

        self.view.loaded_images.on_delete = self.loaded_images_manager.on_delete
        self.view.loaded_images.on_shift_down = self.loaded_images_manager.on_shift_down
        self.view.loaded_images.on_shift_up = self.loaded_images_manager.on_shift_up

        self.view.toolbox.add_listener(listener=self.on_tool_selected)
        self.view.layouts_toolbox.add_listener(listener=self.on_tool_selected)

    def on_tool_selected(self, action: str) -> None:
        layout_tool = self.view.layouts.get(action)
        if layout_tool is not None:
            if layout_tool.layout is None:
                logger.error(f"No existe una plantilla configurada para '{action}'")
                return
            required_images = count_cells(layout_tool.layout)
            if required_images > len(self.models):
                Messagebox.show_error(
                    message="No se cuenta con la cantidad de imágenes necesarias",
                    title="Error",
                )
                logger.error(
                    f"La plantilla necesita {required_images} imágenes y solo hay {len(self.models)}"
                )
                return
            self.collage_model.layout = layout_tool.layout
            self._refresh_display()
            return

        tool = self.view.tools.get(action)
        if tool is None:
            logger.error(f"No existe una operación configurada para '{action}'")
            return

        if tool.operation is None:
            logger.error(f"No existe una operación configurada para '{action}'")
            return

        arguments: list[str | float | int | Color] = []
        for prompt, input_type in tool.args or ():
            value = ask_input(
                parent=self.view,
                value_type=input_type,
                title=tool.description,
                prompt=prompt,
            )
            logger.debug(f"Se obtuvo un valor {value}")
            if value is None:
                return
            arguments.append(value)

        tool.operation(self.collage_model.style, *arguments)
        self._refresh_display()

    def save_collage(self, *args: Any, **kwargs: Any) -> None:
        if not self.models or len(self.models) < count_cells(self.collage_model.layout):
            return

        self.collage_model.images = self.models
        self.collage_model.compose()
        save_image_from_dialog(parent=self.view, model=self.collage_model.canvas)

    def _refresh_display(self) -> None:
        if not self.models:
            self.view.display.clear_image()
        elif len(self.models) < count_cells(self.collage_model.layout):
            required_images = count_cells(self.collage_model.layout)
            logger.error(
                f"La plantilla necesita {required_images} imágenes y solo hay {len(self.models)}"
            )
            self.view.display.clear_image()
        else:
            self.collage_model.images = self.models
            self.collage_model.compose()
            self.view.display.set_image(self.collage_model.canvas)

        image_metadata = self.view.status_bar.image_metadata
        if image_metadata.size != self.collage_model.style.collage_size:
            image_metadata.size = self.collage_model.style.collage_size
            self.view.status_bar.set_image_metadata(image_metadata)
