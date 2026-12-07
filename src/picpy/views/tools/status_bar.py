from tkinter import Misc

import ttkbootstrap as ttk
import ttkbootstrap.constants as c

from picpy.models.image_metadata import ImageMetadata
from picpy.utils.logger import logger
from picpy.views.globals.var_frame import VarFrame


class StatusBar(ttk.Frame):
    def __init__(
        self,
        master: Misc,
        image_metadata: ImageMetadata | None = None,
        padding: int | tuple[int, int] = 5,
        *args,
        **kwargs,
    ) -> None:
        self.image_metadata = image_metadata or ImageMetadata()
        super().__init__(master, padding=padding, **kwargs)

        self._build_ui()

    @logger.catch
    def refresh(self):
        self.destroy()
        self._build_ui()

    def set_image_metadata(self, image_metadata: ImageMetadata) -> None:
        self.image_metadata = image_metadata
        for child in self.winfo_children():
            child.destroy()
        self._build_ui()

    @logger.catch
    def _build_ui(self):
        metadata = self.image_metadata
        var_frames = [
            VarFrame(self, var_name="Nombre", var_value=metadata.name),
            VarFrame(
                self,
                var_name="Tamaño",
                var_value=" X ".join(f"{v}px" for v in metadata.size),
            ),
            VarFrame(self, var_name="Directorio", var_value=metadata.path),
        ]
        chars = [
            max(len(frame.var_name), len(str(frame.var_value))) for frame in var_frames
        ]

        for i, frame in enumerate(var_frames):
            self.columnconfigure(i, weight=chars[i])
            frame.grid(row=0, column=i, padx=0, pady=0, sticky=c.EW)


if __name__ == "__main__":
    from pathlib import Path

    from picpy.views.globals.window import Window

    app = Window()

    metadata = ImageMetadata(name="image.png", size=(100, 100), path=Path.cwd())
    status_bar = StatusBar(app, metadata)
    status_bar.pack(side=c.BOTTOM, fill=c.X)

    app.mainloop()
