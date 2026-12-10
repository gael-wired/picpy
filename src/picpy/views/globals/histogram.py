import numpy as np
import ttkbootstrap as ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from numpy.typing import NDArray

from picpy.operations.image_operations import get_histogram


def show_histogram(
    array: NDArray[np.float32],
) -> ttk.Toplevel:
    window = ttk.Toplevel(title="Histograma")
    window.geometry("640x480")

    figure = Figure(figsize=(6.4, 4.8), dpi=100)
    axes = figure.subplots()
    axes.set_title("Distribución de intensidades")
    axes.set_xlabel("Nivel")
    axes.set_ylabel("Frecuencia")
    axes.set_xlim(0, 255)
    axes.grid(alpha=0.25)

    levels = np.arange(256)
    if array.ndim == 2:
        axes.plot(levels, get_histogram(array), color="black")
    else:
        channel_colors = ("red", "green", "blue")
        for channel, color in zip(range(array.shape[-1]), channel_colors):
            axes.plot(
                levels,
                get_histogram(array[..., channel]),
                color=color,
                label=color,
            )
        axes.legend()

    figure.tight_layout()

    canvas = FigureCanvasTkAgg(figure, master=window)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

    return window
