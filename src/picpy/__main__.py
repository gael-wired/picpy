from ttkbootstrap import constants as c

from picpy.controllers.main_controller import MainController
from picpy.views.globals.window import Window
from picpy.views.main_view import MainView


def main() -> None:
    window = Window()
    window.rowconfigure(index=0, weight=1)
    window.columnconfigure(index=0, weight=1)

    main_view = MainView(master=window)
    main_view.grid(row=0, column=0, sticky=c.NSEW)
    MainController(main_view=main_view)
    window.mainloop()


if __name__ == "__main__":
    main()
