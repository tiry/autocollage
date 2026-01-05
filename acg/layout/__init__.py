from abc import ABC, abstractmethod
import pandas as pd
from PIL import Image
from dataclasses import dataclass, field
from acg.loader import ImageData


@dataclass
class LayoutParameters:
    screen_size: tuple
    spacing: int = 0
    margin: int = 0

@dataclass
class Screen:
    size: tuple
    images: list[ImageData] = field(default_factory=list)

class AutoLayout(ABC):

    @abstractmethod
    def create_layout(self, rects:pd.DataFrame, parameters) -> list[Screen]:
        """Create layout from the given rectangles."""
        pass
