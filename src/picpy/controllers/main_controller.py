from typing import Any

from picpy.controllers.collage_edit_controller import CollageEditController
from picpy.controllers.loaded_images_manager import LoadedImagesManager
from picpy.controllers.single_image_controller import SingleImageController
from picpy.models.collage_model import CollageModel
from picpy.models.image_model import ImageModel
from picpy.views.globals.save_image import save_image_from_dialog
from picpy.views.main_view import MainView


class MainController:
    """Composes the controllers that make up the main application view."""

    def __init__(self, main_view: MainView) -> None:
        self.current_model: ImageModel | None = None
        models: list[ImageModel] = []
        self.main_view: MainView = main_view
        self.loaded_images_manager = LoadedImagesManager(models=models)
        self.image_controller = SingleImageController(
            main_view.edit_image_view,
            models=models,
            loaded_images_manager=self.loaded_images_manager,
            get_current_model=self.get_current_model,
            set_current_model=self.set_current_model,
        )
        self.collage_model = CollageModel()
        self.collage_controller = CollageEditController(
            main_view.edit_collage_view,
            collage_model=self.collage_model,
            models=models,
            loaded_images_manager=self.loaded_images_manager,
            set_current_model=self.set_current_model,
        )
        main_view.edit_image_view.set_on_save_image(self.save_current)

    def get_current_model(self) -> ImageModel | None:
        return self.current_model

    def set_current_model(self, model: ImageModel) -> None:
        self.current_model = model

    def save_current(self, *args: Any, **kwargs: Any) -> None:
        current_model = self.current_model
        if not current_model:
            return

        save_image_from_dialog(parent=self.main_view, model=current_model)
