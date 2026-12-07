from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal


@dataclass(frozen=True)
class Cell:
    pass


@dataclass
class Split:
    axis: Literal["h", "v"]
    children: list[Node]
    weights: list[float] = field(default_factory=list)


def count_cells(node: Node) -> int:
    if isinstance(node, Cell):
        return 1
    return sum(count_cells(node=child) for child in node.children)


type Node = Cell | Split

ONE = Cell()
TWO_SIDE = Split(axis="h", children=[ONE, ONE])
TWO_STACK = Split(axis="v", children=[ONE, ONE])

BIG_LEFT_TWO_RIGHT = Split(axis="h", children=[ONE, TWO_STACK])
BIG_RIGHT_TWO_LEFT = Split(axis="h", children=[TWO_STACK, ONE])

BIG_TOP_TWO_BOTTOM = Split(axis="v", children=[ONE, TWO_SIDE])
BIG_BOTTOM_TWO_TOP = Split(axis="v", children=[TWO_SIDE, ONE])

FOUR_GRID = Split(axis="v", children=[TWO_SIDE, TWO_SIDE])

TREE_SIDE = Split(axis="h", children=[ONE, ONE, ONE])
TREE_STACK = Split(axis="v", children=[ONE, ONE, ONE])
