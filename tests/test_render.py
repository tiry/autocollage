from acg.render import Factory, RenderParameters, Renderer
from acg.render.Picture import PicRenderer
from acg.render.Html import HtmlRenderer
from acg.layout.RPack import BinPacker
from acg.layout import LayoutParameters
from acg.loader import Loader, LoaderParameters
from acg.loader.RandomLoader import RandomLoader
import pandas as pd
import tempfile
from pathlib import Path

def test_render_factory():
    renderer = Factory.get_renderer("html")
    assert isinstance(renderer, HtmlRenderer)

    renderer = Factory.get_renderer("png")
    assert isinstance(renderer, PicRenderer)

def get_test_rects():
    return {
        'source': ['img1', 'img2', 'img3', 'img3'],
        'width': [200, 180, 190, 300],
        'height': [400, 220, 100, 100],
        'scale': [1.0, 1.0, 1.0, 1.0],
    }

def test_render_with_subsampling():

    class TestLoader(RandomLoader):
    
        def _readMetadata(self, source: str, parameters: LoaderParameters) -> pd.DataFrame:
            return pd.DataFrame(get_test_rects())
        
    parameters = LoaderParameters(
        source="random://",
        max_height=800,
        sub_sampling=0.5,
        shuffle=False
    )

    loader = TestLoader()
    df = loader.readMetadata("test://", parameters)
    
    packer = BinPacker()
    packer_parameters = LayoutParameters(
        screen_size=(400, 400)
    )
    screens = packer.create_layout(df, packer_parameters)
    assert len(screens) ==2
    total_images = sum(len(screen.images) for screen in screens)
    assert total_images == len(df)

    renderer = Factory.get_renderer("png")

    tmp_path = tempfile.gettempdir() 
 
    render_parameters = RenderParameters(
        output=tmp_path,
        max_screens=-1    )

    renderer.render(loader, screens, render_parameters)

    print(f"Rendered files to {tmp_path}")

    


