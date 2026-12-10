from pathlib import Path
from tkinter import Misc

from PIL import Image
from ttkbootstrap import Querybox

from picpy.models.image_model import ImageModel
from picpy.utils.config import HOME_DIR
from picpy.utils.logger import logger

IMAGE_FILETYPES = [("Imágenes", "*.png *.jpg *.jpeg *.bmp")]


@logger.catch
def save_image_from_dialog(parent: Misc, model: ImageModel | Image.Image) -> None:

    if isinstance(model, ImageModel):
        metadata = model.image_metadata
        initialfile = metadata.path.name if metadata.path is not None else ""
    else:
        metadata = None
        initialfile = "collage.png"

    path = Querybox.get_save_filename(
        parent=parent,
        filetypes=IMAGE_FILETYPES,
        initialdir=(
            metadata.path.parent
            if metadata is not None and metadata.path is not None
            else HOME_DIR
        ),
        initialfile=initialfile,
        native=False,
    )

    if not path:
        return

    if isinstance(model, ImageModel):
        model.save(path)
        model.image_metadata.path = Path(path)
    else:
        model.save(path)
