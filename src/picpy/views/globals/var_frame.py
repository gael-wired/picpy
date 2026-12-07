from tkinter import Misc
from typing import Any

import ttkbootstrap as ttk
import ttkbootstrap.constants as c

from picpy.utils.logger import logger
from picpy.views.globals.labeled_frame import LabeledFrame


class VarFrame(ttk.Frame):
    def __init__(
        self, master: Misc, var_name: str, var_value: Any, **kwargs: Any
    ) -> None:
        self.var_name = var_name
        self.var_value = var_value
        super().__init__(master, padding=5, **kwargs)
        self._build_ui()

    @logger.catch
    def _build_ui(self) -> None:
        varname_frame = LabeledFrame(master=self, text=self.var_name, padding=(15, 5))
        varvalue_label = ttk.Label(master=varname_frame, text=self.var_value)
        varname_frame.pack(padx=2, pady=0, expand=True, fill=c.BOTH)
        varvalue_label.pack(expand=True, fill=c.BOTH)


if __name__ == "__main__":
    from picpy.views.globals.window import Window

    app = Window()

    status_bar = VarFrame(master=app, var_name="var name", var_value="var value")
    status_bar.pack(side=c.BOTTOM, fill=c.X)

    app.mainloop()
