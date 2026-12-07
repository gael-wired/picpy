from tkinter import Misc
from typing import Any

import ttkbootstrap as ttk
import ttkbootstrap.constants as c


class Navbar(ttk.Frame):
    def __init__(
        self,
        master: Misc,
        padding: int | tuple[int, ...] = 0,
        height: int = 75,
        **kwargs: Any,
    ) -> None:
        super().__init__(
            master, padding=padding, borderwidth=10, height=height, **kwargs
        )


if __name__ == "__main__":
    from picpy.views.globals.window import Window

    app = Window()

    navbar = Navbar(master=app)
    navbar.config(bootstyle="danger")
    navbar.pack(side=c.TOP, fill=c.X)

    app.mainloop()
