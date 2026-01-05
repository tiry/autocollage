from abc import ABC, abstractmethod
import pandas as pd
from PIL import Image
from dataclasses import dataclass

@dataclass 
class ImageData:
    source: str
    width: int
    height: int    
    scale: float
    extra_info: dict = None
    left:int = 0
    top:int = 0

@dataclass
class LoaderParameters:
    source: str
    max_height: int
    sub_sampling: float = -1
    max_items: int = -1
    shuffle: bool = True

class Loader(ABC):

    def readMetadata(self, source:str, parameters:LoaderParameters) -> pd.DataFrame:
        """Load data from the specified source."""

        data = self._readMetadata(source, parameters)
        if parameters.sub_sampling > 0:
            data = add_subsample(data, parameters.sub_sampling)
        
        # compute area
        data['area']=data['width']*data['height']
        # shuffle
        if parameters.shuffle:
            data = data.sample(frac=1).reset_index(drop=True)
        return data

    @abstractmethod
    def _readMetadata(self, source:str, parameters:LoaderParameters) -> pd.DataFrame:
        """Load data from the specified source."""
        pass

    @abstractmethod
    def loadPicture(self, source:ImageData) -> Image:
        """Load picture from the specified source."""
        pass

def add_subsample(rects:pd.DataFrame, sub_sampling:float)->pd.DataFrame:
    """Add subsampled versions of the rectangles to the DataFrame."""
    if sub_sampling>0:    
        rects_half = rects.copy()
        rects_half['scale']=sub_sampling*rects_half['scale']
        rects_half['width'] =  (rects_half['width']*rects_half['scale']).astype(int)
        rects_half['height'] = (rects_half['height']*rects_half['scale']).astype(int)
        rects = pd.concat([rects, rects_half], ignore_index=True)
    return rects


