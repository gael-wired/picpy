from tkinter import Misc
from typing import Any

import ttkbootstrap as ttk

from picpy.views.edit_collage_view import EditCollageView
from picpy.views.edit_image_view import EditImageView


class MainView(ttk.Notebook):
    def __init__(self, master: Misc, **kwargs: Any) -> None:
        super().__init__(master=master, **kwargs)
        self.edit_image_view = EditImageView(master=self)
        self.edit_collage_view = EditCollageView(master=self)
        self._build_ui()

    def _build_ui(self) -> None:
        self.add(self.edit_image_view, text="Editar imagen")
        self.add(self.edit_collage_view, text="Editar collage")
