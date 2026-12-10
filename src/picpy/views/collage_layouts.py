from picpy.models.collage_layouts import (
    BIG_BOTTOM_TWO_TOP,
    BIG_LEFT_TWO_RIGHT,
    BIG_RIGHT_TWO_LEFT,
    BIG_TOP_TWO_BOTTOM,
    FOUR_GRID,
    ONE,
    TWO_SIDE,
    TWO_STACK,
)
from picpy.utils.config import assets
from picpy.views.tools.toolbox import Tool

icon_path = assets / "template_icons"


_LAYOUTS: list[Tool] = [
    Tool(
        action="position_1",
        description="Acomoda collage en la posición indicada",
        icon_path=icon_path / "1_grid.png",
        layout=ONE,
    ),
    Tool(
        action="position_2H",
        description="Acomoda collage en la posición indicada",
        icon_path=icon_path / "2_grid_H.png",
        layout=TWO_STACK,
    ),
    Tool(
        action="position_2V",
        description="Acomoda collage en la posición indicada",
        icon_path=icon_path / "2_grid_V.png",
        layout=TWO_SIDE,
    ),
    Tool(
        action="position_3BB",
        description="Acomoda collage en la posición indicada",
        icon_path=icon_path / "3_grid_BB.png",
        layout=BIG_BOTTOM_TWO_TOP,
    ),
    Tool(
        action="position_3BL",
        description="Acomoda collage en la posición indicada",
        icon_path=icon_path / "3_grid_BL.png",
        layout=BIG_LEFT_TWO_RIGHT,
    ),
    Tool(
        action="position_3BR",
        description="Acomoda collage en la posición indicada",
        icon_path=icon_path / "3_grid_BR.png",
        layout=BIG_RIGHT_TWO_LEFT,
    ),
    Tool(
        action="position_3BT",
        description="Acomoda collage en la posición indicada",
        icon_path=icon_path / "3_grid_BT.png",
        layout=BIG_TOP_TWO_BOTTOM,
    ),
    Tool(
        action="position_4",
        description="Acomoda collage en la posición indicada",
        icon_path=icon_path / "4_grid.png",
        layout=FOUR_GRID,
    ),
]


LAYOUTS = {layout.action: layout for layout in _LAYOUTS}
