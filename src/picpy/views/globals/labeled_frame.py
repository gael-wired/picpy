from tkinter import Misc
from typing import Any

import ttkbootstrap as ttk
import ttkbootstrap.constants as c

from picpy.utils.logger import logger


class LabeledFrame(ttk.LabelFrame):
    def __init__(
        self,
        master: Misc,
        text="",
        padding: int | tuple[int, int] = 5,
        *args: Any,
        **kwargs: Any,
    ) -> None:

        super().__init__(master, padding=padding, text=text, *args, **kwargs)
        self._build_ui()

    @logger.catch
    def _build_ui(self) -> None:
        pass


if __name__ == "__main__":
    from picpy.views.globals.window import Window

    window = Window()
    labeled_frame = LabeledFrame(master=window, text="Hello world")
    labeled_frame.pack(fill=c.BOTH, expand=True)
    window.mainloop()
