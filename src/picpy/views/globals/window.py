from math import sqrt

import ttkbootstrap as ttk

from picpy.utils.config import assets, config, project
from picpy.utils.logger import logger


class Window(ttk.Window):
    def __init__(self, **kwargs) -> None:
        phi = (1 + sqrt(5)) / 2

        theme = config["GUI"]["theme"]
        light_theme = theme + "-light"
        dark_theme = theme + "-dark"
        title = project["project"]["name"]
        iconphoto = str(assets / "logo.png")
        size = (int(700 * phi), 700)
        minsize = (int(500 * phi), 500)
        resizable = (True, True)

        def on_close() -> None:
            logger.info("Cerrando ventana principal")

        super().__init__(
            title,
            light_theme=light_theme,
            dark_theme=dark_theme,
            iconphoto=iconphoto,
            size=size,
            minsize=minsize,
            resizable=resizable,
            on_close=on_close,
            **kwargs,
        )

        self.theme_mode = config["GUI"]["mode"]

    @logger.catch
    def mainloop(self, n: int = 0) -> None:
        logger.info("Abriendo ventana principal")
        return super().mainloop(n)


if __name__ == "__main__":
    window = Window()
    window.mainloop()
