
def get_renderer(format: str):

    if format.lower() == 'html':
        from .Html import HtmlRenderer
        return HtmlRenderer()
    elif format.lower() == 'png':
        from .Picture import PicRenderer
        return PicRenderer()
    else:
        raise ValueError(f"Unsupported format: {format}")