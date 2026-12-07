from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ImageMetadata:
    name: str = field(default="")
    path: Path | None = field(default=None)
    size: tuple[int, int] = field(default_factory=lambda: (0, 0))
