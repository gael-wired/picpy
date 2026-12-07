from types import SimpleNamespace

import pytest

from picpy.views.globals.labeled_frame import LabeledFrame
from picpy.views.globals.tk_image import TkImage
from picpy.views.globals.var_frame import VarFrame
from picpy.views.main_view import MainView


class TestWindow:
    def test_window_render(self, window):
        window.update()
        assert window.winfo_exists()
        assert window.winfo_ismapped()


class TestMainView:
    def test_main_view_initializes_notebook(self, window):
        main_view = MainView(master=window)
        main_view.pack()
        window.update()

        assert main_view.winfo_exists()
        assert main_view.index("end") == 1

        main_view.destroy()


class TestLabeledFrame:
    @pytest.fixture
    def labeled_frame(self, window):
        labeled_frame = LabeledFrame(window, "Hello world")
        labeled_frame.pack()
        window.update()
        yield labeled_frame
        labeled_frame.destroy()

    def test_labeled_frame_render(self, labeled_frame):
        assert labeled_frame.winfo_exists()
        assert labeled_frame.winfo_ismapped()


class TestVarFrame:
    @pytest.fixture
    def var_frame(self, window):
        var_frame = VarFrame(window, "var name", "var value")
        var_frame.pack()
        window.update()
        yield var_frame
        var_frame.destroy()

    def test_var_frame_render(self, var_frame):
        assert var_frame.winfo_exists()
        assert var_frame.winfo_ismapped()


class TestTkImage:
    @pytest.fixture
    def tk_image(self, window, lena_model):
        tk_image = TkImage(window, lena_model)
        tk_image.pack()
        window.update()
        yield tk_image
        tk_image.destroy()

    def test_tk_image_render(self, tk_image):
        assert tk_image.winfo_exists()
        assert tk_image.winfo_ismapped()

    def test_tk_image_fits_available_width(self, tk_image):
        tk_image._on_resize(SimpleNamespace(width=32, height=64))

        assert tk_image.photo is not None
        assert tk_image.photo.width() == 32
        assert tk_image.photo.height() == 32

    def test_tk_image_fits_by_height_when_height_is_limiting(self, tk_image):
        tk_image._on_resize(SimpleNamespace(width=64, height=16))

        assert tk_image.photo is not None
        assert tk_image.photo.width() == 16
        assert tk_image.photo.height() == 16
