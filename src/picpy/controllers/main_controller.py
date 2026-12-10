from PIL import ImageMode

from picpy.controllers.loaded_images_manager import LoadedImagesManager
from picpy.controllers.single_image_controller import SingleImageController
from picpy.models.image_model import ImageModel
from picpy.views.main_view import MainView


class MainController:
    """Composes the controllers that make up the main application view."""

    def __init__(self, main_view: MainView) -> None:
        self.current_model: ImageModel | None = None
        models: list[ImageModel] = []

        self.loaded_images_manager = LoadedImagesManager(models=models)
        self.image_controller = SingleImageController(
            main_view.edit_image_view,
            models=models,
            loaded_images_manager=self.loaded_images_manager,
            get_current_model=self.get_current_model,
            set_current_model=self.set_current_model,
        )

    def get_current_model(self) -> ImageModel | None:
        return self.current_model

    def set_current_model(self, model: ImageModel) -> None:
        self.current_model = model
