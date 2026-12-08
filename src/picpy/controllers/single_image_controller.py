from picpy.models.image_model import ImageModel
from picpy.views.edit_image_view import EditImageView
from picpy.views.globals.open_image import load_images_from_dialog


class SingleImageController:
    def __init__(self, edit_image_view: EditImageView) -> None:
        self.view = edit_image_view
        self.models: list[ImageModel] = []
        self.selected_index: int | None = None
        self._bind_events()
        self._refresh_view()

    @property
    def current_model(self) -> ImageModel | None:
        if self.selected_index is None:
            return None
        return self.models[self.selected_index]

    def open_images(self) -> None:
        new_models = load_images_from_dialog()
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

    def _refresh_display(self) -> None:
        model = self.current_model
        if model is None:
            return

        self.view.status_bar.set_image_metadata(model.image_metadata)
        self.view.display.set_model(model)
