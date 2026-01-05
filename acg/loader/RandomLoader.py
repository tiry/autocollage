from acg.loader import Loader, LoaderParameters, ImageData
from acg.Const import PIC_EXTENSIONS
from dataclasses import dataclass, asdict
from random import randint
import pandas as pd

class RandomLoader(Loader):
    
    def _readMetadata(self, source: str, parameters: LoaderParameters) -> pd.DataFrame:
        """Load metadata from a file source."""

        if parameters.max_items < 0:
            parameters.max_items = 100

        loaded_data = pd.DataFrame()
        dlist = []
        for _ in range(0, parameters.max_items):

            dlist.append(asdict(ImageData(
                source="random",
                width=randint(50, parameters.max_height),
                height=randint(50, parameters.max_height),
                scale=1.0
            )))

        loaded_data = pd.DataFrame(dlist)

        return loaded_data
       
    def loadPicture(self, source: ImageData) -> 'Image':
        """Load picture from a file source."""
        from PIL import Image

        red = randint(1, 255)
        blue = randint(1, 255)
        green = randint(1, 255)

        return Image.new("RGB", (source.width, source.height), color=(red, blue, green))
        

