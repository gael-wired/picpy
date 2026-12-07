from picpy.controllers.single_image_controller import SingleImageController
from picpy.views.main_view import MainView


class MainController:
    """Composes the controllers that make up the main application view."""

    def __init__(self, main_view: MainView) -> None:
        self.image_controller = SingleImageController(main_view.edit_image_view)
