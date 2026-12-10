from collections.abc import Callable
from tkinter import Misc
from typing import Any

import ttkbootstrap as ttk
from ttkbootstrap import constants as c

from picpy.models.image_model import ImageModel
from picpy.views.globals.tk_image import TkImage
from picpy.views.tools.tool_icon_button import ToolIconButton


class TkLoadedImage(ttk.Frame):
    def __init__(
        self,
        master: Misc,
        index: int,
        model: ImageModel | None = None,
        on_click: Callable[[Any], None] | None = None,
        fit_to_container: bool = True,
        on_delete: Callable[[int], None] | None = None,
        on_request_shift_up: Callable[[int], None] | None = None,
        on_request_shift_down: Callable[[int], None] | None = None,
        **kwargs: Any,
    ) -> None:
        super().__init__(master, **kwargs)

        self.index = index

        if not on_delete:
            on_delete = lambda _index: None
        if not on_request_shift_up:
            on_request_shift_up = lambda _index: None
        if not on_request_shift_down:
            on_request_shift_down = lambda _index: None

        self.image = TkImage(
            self,
            model=model,
            on_click=on_click,
            fit_to_container=fit_to_container,
        )
        self.image.grid(
            row=0,
            column=0,
            columnspan=3,
            sticky=c.NSEW if fit_to_container else c.EW,
        )

        self.delete_button = ToolIconButton(
            self, "delete", "delete", "Eliminar imagen", bootstyle="danger"
        )
        self.delete_button.add_listener(lambda _action: on_delete(self.index))

        self.shift_up_button = ToolIconButton(
            self, "arrow-up", "shift_up", "Subir", bootstyle="secondary"
        )
        self.shift_up_button.add_listener(
            lambda _action: on_request_shift_up(self.index)
        )

        self.shift_down_button = ToolIconButton(
            self, "arrow-down", "shift_down", "Bajar", bootstyle="secondary"
        )
        self.shift_down_button.add_listener(
            lambda _action: on_request_shift_down(self.index)
        )

        for column in range(3):
            self.columnconfigure(index=column, weight=1)

        if fit_to_container:
            self.rowconfigure(index=0, weight=1)

        self.delete_button.grid(row=1, column=0, sticky=c.EW, padx=1)
        self.shift_up_button.grid(row=1, column=1, sticky=c.EW, padx=1)
        self.shift_down_button.grid(row=1, column=2, sticky=c.EW, padx=1)
