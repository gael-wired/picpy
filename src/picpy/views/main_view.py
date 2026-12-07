from tkinter import Misc
from typing import Any

import ttkbootstrap as ttk

from picpy.views.edit_image_view import EditImageView


class MainView(ttk.Notebook):
    def __init__(self, master: Misc, **kwargs: Any) -> None:
        super().__init__(master=master, **kwargs)
        self.edit_image_view = EditImageView(master=self)
        self._build_ui()

    def _build_ui(self) -> None:
        self.add(self.edit_image_view, text="Editar imagen")
