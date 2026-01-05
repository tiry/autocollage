from acg.loader import Factory, LoaderParameters, Loader
from acg.loader.FileLoader import FileLoader
from acg.loader.RandomLoader import RandomLoader

def test_loader_factory():
    loader = Factory.get_loader("random://")
    assert isinstance(loader, RandomLoader)

    loader = Factory.get_loader("/some/folder/")
    assert isinstance(loader, FileLoader)


def test_random_loader():
    loader = RandomLoader()
    parameters = LoaderParameters(
        source="random://",
        max_items=10,
        max_height=500,
    )
    df = loader.readMetadata(parameters.source, parameters)
    assert len(df) == 10
    assert all(df['width'] <= 500)
    assert all(df['height'] <= 500)


def test_sub_sampling():
    loader = RandomLoader()
    parameters = LoaderParameters(
        source="random://",
        max_items=2,
        max_height=500,
        sub_sampling=0.5,
        shuffle=False
    )
    df = loader.readMetadata(parameters.source, parameters)
    assert len(df) == 4
    assert abs(df.iloc[0]['width'] - df.iloc[2]['width'] * 2) <= 1
    assert abs(df.iloc[0]['height'] - df.iloc[2]['height'] * 2) <= 1 
    assert abs(df.iloc[1]['width'] - df.iloc[3]['width'] * 2) <= 1
    assert abs(df.iloc[1]['height'] - df.iloc[3]['height'] * 2) <= 1

def test_file_loader():
    loader = FileLoader()
    parameters = LoaderParameters(
        source="tests/data/",
        max_height=500,
        shuffle=False
    )
    df = loader.readMetadata(parameters.source, parameters)
    assert len(df) == 5
    #print(df)
    
