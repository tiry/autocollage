
from acg.loader import Loader, LoaderParameters, ImageData
from acg.Const import PIC_EXTENSIONS
from dataclasses import dataclass, asdict
import pandas as pd
from pathlib import Path
import os
from PIL import Image

def load_data(folder_path:str, max_height:int=1600, sub_sampling:float=0.6)->pd.DataFrame:

    folder_path = Path(folder_path).expanduser()

    images_to_process = []
    for image_file in os.listdir(folder_path):

        if image_file.lower().endswith(PIC_EXTENSIONS):
            #print(f"Loading {image_file}")
            image = Image.open(f"{folder_path}/{image_file}")
            #print(f"size : {image.size}")
            w=image.size[0]
            h=image.size[1]
            scale=1.0
            if h>max_height:
                scale = max_height / h
                w = int(w * scale)
                h = max_height

            data = ImageData(
                source=image_file,
                width=w,
                height=h,
                scale=scale
            )

            images_to_process.append(asdict(data))   

    rects = pd.DataFrame(images_to_process)
    print(f"loaded {len(rects)} images from {folder_path}")
    return rects

class FileLoader(Loader):
    
    def _readMetadata(self, source: str, parameters: LoaderParameters) -> pd.DataFrame:
        """Load metadata from a file source."""

        load_data_params = {
            "folder_path": parameters.source,
            "max_height": parameters.max_height,
            "sub_sampling": parameters.sub_sampling
        }
        loaded_data = load_data(**load_data_params)
        return loaded_data
       
    def loadPicture(self, source: ImageData) -> 'Image':
        """Load picture from a file source."""
        from PIL import Image
        return Image.open(source, **parameters)


