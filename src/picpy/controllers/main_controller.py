from ttkbootstrap import constants as c

from picpy.models.ImageModel import ImageModel
from picpy.views.globals.open_image import load_images_from_dialog
from picpy.views.globals.window import Window
from picpy.views.main_view import MainView


class MainController:
    def __init__(self, main_view: MainView) -> None:
        self.view: MainView = main_view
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
        new_models: list[ImageModel] = load_images_from_dialog()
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
        model: ImageModel | None = self.current_model
        if model is None:
            return

        self.view.status_bar.image_metadata = model.image_metadata
        self.view.status_bar._build_ui()
        self.view.display.set_model(model)


if __name__ == "__main__":
    from picpy.views.globals.window import Window

    window: Window = Window()
    window.rowconfigure(index=0, weight=1)
    window.columnconfigure(index=0, weight=1)

    main_view: MainView = MainView(master=window)
    main_view.grid(row=0, column=0, sticky=c.NSEW)
    controller: MainController = MainController(main_view)
    window.mainloop()
