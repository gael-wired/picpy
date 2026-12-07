from tkinter import Misc
from typing import Any

import ttkbootstrap as ttk
import ttkbootstrap.constants as c


class Sidebar(ttk.Frame):
    def __init__(
        self,
        master: Misc,
        padding: int | tuple[int, ...] = 0,
        width: int = 200,
        **kwargs: Any,
    ) -> None:
        borderwidth = 10
        super().__init__(
            master,
            padding=padding,
            borderwidth=borderwidth,
            width=width,
            **kwargs,
        )


if __name__ == "__main__":
    from picpy.views.globals.window import Window

    app = Window()

    sidebar = Sidebar(app)
    sidebar.config(bootstyle="danger")
    sidebar.pack(side=c.LEFT, fill=c.Y)

    app.mainloop()
