from acg.layout import Factory, LayoutParameters
from acg.layout.RPack import BinPacker
from acg.loader import Loader, LoaderParameters
import pandas as pd

def test_layout_factory():
    packer = Factory.get_layout("rpack")
    assert isinstance(packer, BinPacker)


def get_test_rects():
    return {
        'source': ['img1', 'img2', 'img3', 'img3'],
        'width': [200, 180, 190, 300],
        'height': [400, 220, 100, 100],
        'scale': [1.0, 1.0, 1.0, 1.0],
    }

def test_bin_packer():
    packer = BinPacker()
    df = pd.DataFrame(get_test_rects())
    df['area'] = df['width'] * df['height']

    parameters = LayoutParameters(
        screen_size=(400, 400)
    )

    screens = packer.create_layout(df, parameters)
    assert len(screens) ==2
    total_images = sum(len(screen.images) for screen in screens)
    assert total_images == len(df)

    assert len(screens[0].images) ==3
    assert len(screens[1].images) ==1
    
def test_bin_packer_with_subsampling():

    class TestLoader(Loader):
    
        def _readMetadata(self, source: str, parameters: LoaderParameters) -> pd.DataFrame:
            return pd.DataFrame(get_test_rects())
        
        def loadPicture(self, source):
            pass

    parameters = LoaderParameters(
        source="random://",
        max_height=800,
        sub_sampling=0.5,
        shuffle=False
    )

    df = TestLoader().readMetadata("test://", parameters)
    
    packer = BinPacker()
    packer_parameters = LayoutParameters(
        screen_size=(400, 400)
    )
    screens = packer.create_layout(df, packer_parameters)
    assert len(screens) ==2
    total_images = sum(len(screen.images) for screen in screens)
    assert total_images == len(df)
