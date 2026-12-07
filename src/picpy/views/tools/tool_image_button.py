from pathlib import Path
from tkinter import Misc

from PIL.ImageTk import Image, PhotoImage

from picpy.utils.config import config
from picpy.views.tools.tool_button import ToolButton


class ToolImageButton(ToolButton):
    def __init__(
        self,
        master: Misc,
        icon_path: Path | str,
        action: str,
        description: str | None = None,
        padding: int | tuple[int, int] = 5,
        size: tuple[int, int] = (35, 35),
        **kwargs,
    ):
        image = Image.open(icon_path).resize(size=size)
        icon = PhotoImage(image)

        super().__init__(master, icon, action, description, padding, **kwargs)


if __name__ == "__main__":
    from picpy.views.globals.window import Window

    window = Window()
    icon_path = Path(config["assets"]["path"]) / "template_icons" / "1_grid.png"
    tool_button = ToolImageButton(window, icon_path, "debug", "HELLO WORLD")
    tool_button.pack()
    window.mainloop()
