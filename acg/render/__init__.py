from abc import ABC, abstractmethod
import pandas as pd
from PIL import Image
from dataclasses import dataclass
from acg.layout import Screen
from acg.loader import Loader
from typing import Any

@dataclass
class RenderParameters:
    output: str
    max_screens: int = -1

class Renderer(ABC):

    @abstractmethod
    def render(self, loader:Loader, screens:list[Screen], parameter:RenderParameters) -> Any:
        pass
