from __future__ import annotations
from typing import List, Literal
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Cell:
    pass


@dataclass
class Split:
    axis: Literal["h", "v"]
    children: List[Node]
    weights: List[float] = field(default_factory=list)


def count_cells(node: Node):
    if isinstance(node, Cell):
        return 1
    return sum(count_cells(child) for child in node.children)


Node = Cell | Split

ONE = Cell()
TWO_SIDE = Split("h", [ONE, ONE])
TWO_STACK = Split("v", [ONE, ONE])

BIG_LEFT_TWO_RIGHT = Split("h", [ONE, TWO_STACK])
BIG_RIGHT_TWO_LEFT = Split("h", [TWO_STACK, ONE])

BIG_TOP_TWO_BOTTOM = Split("v", [ONE, TWO_SIDE])
BIG_BOTTOM_TWO_TOP = Split("v", [TWO_SIDE, ONE])

FOUR_GRID = Split("v", [TWO_SIDE, TWO_SIDE])

TREE_SIDE = Split("h", [ONE, ONE, ONE])
TREE_STACK = Split("v", [ONE, ONE, ONE])
