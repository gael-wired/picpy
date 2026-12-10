from tkinter import Misc

from PIL import UnidentifiedImageError
from ttkbootstrap import Messagebox, Querybox

from picpy.models.image_model import ImageModel
from picpy.utils.config import HOME_DIR
from picpy.utils.logger import logger

IMAGE_FILETYPES = [("Imágenes", "*.png *.jpg *.jpeg *.bmp")]


@logger.catch
def load_images_from_dialog(parent: Misc) -> list[ImageModel]:
    """Abre el diálogo de archivos y devuelve un ImageModel por cada imagen válida."""
    paths = Querybox.get_open_filenames(
        parent=parent, filetypes=IMAGE_FILETYPES, initialdir=HOME_DIR, native=False
    )
    models: list[ImageModel] = []
    if not paths:
        return models

    for path in paths:
        model = ImageModel()
        try:
            model.load_image(path)
        except FileNotFoundError:
            Messagebox.show_error(
                parent=parent,
                title="Error",
                message=f"No se encontró el archivo:\n{path}",
            )
        except UnidentifiedImageError:
            Messagebox.show_error(
                parent=parent,
                title="Error",
                message=f"No es una imagen válida:\n{path}",
            )
        else:
            models.append(model)
            logger.debug(f"Imagen cargada: {path}")

    return models
