from collections.abc import Callable
from tkinter import Misc

import ttkbootstrap as ttk
from ttkbootstrap import constants as c

from picpy.views.globals.tk_image import TkImage
from picpy.views.image_filters import IMAGE_FILTERS
from picpy.views.image_tools import TOOLS
from picpy.views.tools.loaded_images import LoadedImages
from picpy.views.tools.status_bar import StatusBar
from picpy.views.tools.tool_icon_button import ToolIconButton
from picpy.views.tools.toolbox import Tool, ToolBox


class EditImageView(ttk.Frame):
    def __init__(
        self, master: Misc, on_click_edit: Callable[[str], None] | None = None
    ) -> None:
        self.toolbox: ToolBox
        self.loaded_images: LoadedImages
        self.display: TkImage
        self.status_bar: StatusBar
        self.save_button: ToolIconButton
        self.tools: dict[str, Tool] = TOOLS
        self.filters: dict[str, Tool] = IMAGE_FILTERS
        self._on_click_edit = on_click_edit
        super().__init__(master=master)
        self._build_ui()

    def _build_ui(self) -> None:
        self._config_grid()

        self.toolbox = ToolBox(master=self, tools=list(self.tools.values()))
        self.filter_toolbox = ToolBox(
            master=self, tools=list(self.filters.values()), title="Filtros"
        )

        if self._on_click_edit:
            self.toolbox.add_listener(self._on_click_edit)

        self.save_button = ToolIconButton(
            self, "content-save", "save", "Guardar imagen", bootstyle=c.SUCCESS
        )
        self.display = TkImage(master=self)
        self.loaded_images = LoadedImages(master=self)
        self.status_bar = StatusBar(master=self)

        self.save_button.grid(row=0, column=0, sticky=c.EW)
        self.toolbox.grid(row=1, column=0, sticky=c.NSEW)
        self.filter_toolbox.grid(row=2, column=0, sticky=c.NSEW)
        self.display.grid(row=0, column=1, rowspan=3, sticky=c.NSEW)
        self.loaded_images.grid(row=0, column=2, rowspan=3, sticky=c.NS)
        self.status_bar.grid(row=3, column=1, sticky=c.EW)

    def _config_grid(self) -> None:
        self.columnconfigure(index=0, weight=0)
        self.columnconfigure(index=1, weight=1)
        self.columnconfigure(index=2, weight=0)
        self.rowconfigure(index=0, weight=0)
        self.rowconfigure(index=1, weight=0)
        self.rowconfigure(index=2, weight=1)
        self.rowconfigure(index=3, weight=0)

    def set_on_load_image(self, callback: Callable[[], None]) -> None:
        self.loaded_images.set_on_load_image(callback)

    def set_on_save_image(self, on_save_image: Callable) -> None:
        self.save_button.add_listener(on_save_image)


if __name__ == "__main__":
    from picpy.views.globals.window import Window

    window = Window()
    window.rowconfigure(index=0, weight=1)
    window.columnconfigure(index=0, weight=1)

    main_view = EditImageView(master=window)
    main_view.grid(row=0, column=0, sticky=c.NSEW)
    window.mainloop()
