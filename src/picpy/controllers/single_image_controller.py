from picpy.controllers.loaded_images_manager import LoadedImagesManager
from picpy.models.image_model import ImageModel
from picpy.utils.logger import logger
from picpy.views.edit_image_view import EditImageView
from picpy.views.globals.input_dialog import ask_input
from picpy.views.globals.open_image import load_images_from_dialog
from picpy.views.globals.save_image import save_image_from_dialog


class SingleImageController:
    def __init__(
        self,
        edit_image_view: EditImageView,
        models: list[ImageModel],
        loaded_images_manager: LoadedImagesManager,
    ) -> None:
        self.view = edit_image_view
        self.loaded_images_manager: LoadedImagesManager = loaded_images_manager
        self.models = models
        self.selected_index: int | None = None
        self._bind_events()
        self._refresh_view()

    @property
    def current_model(self) -> ImageModel | None:
        if self.selected_index is None:
            return None
        return self.models[self.selected_index]

    def open_images(self) -> None:
        new_models = load_images_from_dialog(self.view)
        if not new_models:
            return
        self.models.extend(new_models)
        self.selected_index = len(self.models) - 1
        self._refresh_view()

    def on_image_selected(self, index: int) -> None:
        if not 0 <= index < len(self.models):
            return
        self.selected_index = index
        self._refresh_display()

    def _refresh_view(self) -> None:
        self.view.loaded_images.set_images(images=self.models)
        self._refresh_display()

    def _bind_events(self) -> None:
        self.view.set_on_load_image(callback=self.open_images)
        self.view.loaded_images.add_listener(listener=self.on_image_selected)

        self.view.loaded_images.on_delete = self.loaded_images_manager.on_delete
        self.view.loaded_images.on_shift_down = self.loaded_images_manager.on_shift_down
        self.view.loaded_images.on_shift_up = self.loaded_images_manager.on_shift_up

        self.view.toolbox.add_listener(listener=self.on_tool_selected)
        self.view.filter_toolbox.add_listener(listener=self.on_tool_selected)

    def on_tool_selected(self, action: str) -> None:
        model = self.current_model
        if model is None:
            return

        tool = self.view.tools.get(action, None) or self.view.filters.get(action, None)
        if tool is None:
            logger.error(f"No existe una operación configurada para '{action}'")
            return

        if action == "undo":
            model.undo()
            return

        if tool.operation is None:
            logger.error(f"No existe una operación configurada para '{action}'")
            return

        arguments: list[str | float | int] = []
        for index, value_type in enumerate(tool.args or ()):
            value = ask_input(
                parent=self.view,
                value_type=value_type[1],
                title=tool.description,
                prompt=value_type[0],
            )
            logger.debug(f"Se obtuvo un valor {value}")
            if value is None:
                return
            arguments.append(value)

        model.apply_operation(tool.operation, *arguments)

    def _refresh_display(self) -> None:
        model = self.current_model
        if model is None:
            return

        self.view.status_bar.set_image_metadata(model.image_metadata)
        self.view.display.set_model(model)
