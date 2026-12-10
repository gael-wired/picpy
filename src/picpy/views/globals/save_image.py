from tkinter import Misc

from ttkbootstrap import Querybox

from picpy.models.image_model import ImageModel
from picpy.utils.config import HOME_DIR
from picpy.utils.logger import logger

IMAGE_FILETYPES = [("Imágenes", "*.png *.jpg *.jpeg *.bmp")]


@logger.catch
def save_image_from_dialog(parent: Misc, model: ImageModel) -> None:
    """Abre el diálogo de archivos y devuelve un ImageModel por cada imagen válida."""

    path = Querybox.get_save_filename(
        parent=parent, filetypes=IMAGE_FILETYPES, initialdir=HOME_DIR, native=False
    )

    if not path:
        return

    model.save(path)
