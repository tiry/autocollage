
def get_loader(source: str):

    src_str = str(source).lower()

    if src_str.startswith('random'):
        from .RandomLoader import RandomLoader
        return RandomLoader()
    else:
        from .FileLoader import FileLoader
        return FileLoader()
