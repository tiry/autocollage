import click
import os
from pathlib import Path
from acg.Const import RES_4K, RES_UHD
from acg.loader.Factory import get_loader
from acg.loader import LoaderParameters
from acg.layout.Factory import get_layout
from acg.layout import Screen, LayoutParameters
from acg.render.Factory import get_renderer
from acg.render import RenderParameters
import pandas as pd

@click.command()
@click.option('--out', default='out', help='Output directory.')
@click.option('--input', default='~/Pictures/f/', help='Input directory.')
@click.option('--format', default='png', help='Generated image format.')
@click.option('--size', default=f'{RES_UHD}', help='Screen size as WIDTH,HEIGHT, e.g., 4096,2160.')
def command(out, input, format, size):

    """Command line interface for the collage generator."""
    width, height = map(int, size.strip('()').split(','))
    print(f"Output directory: {out}")
    print(f"Input directory: {input}")
    print(f"Image format: {format}")
    print(f"Screen size: {width}x{height}")


    out = Path(out).expanduser()
    try:
        input = Path(input).expanduser()
    except Exception as e:
        pass
    
    if format.lower() not in ['png', 'html']:
        print(f"Unsupported format: {format}. Supported formats are png, html")
        return

    # get Loader
    loader = get_loader(input)

    # get Layout Generator
    solver = get_layout('rpack')

    # get Renderer
    renderer = get_renderer(format)

    os.makedirs(out, exist_ok=True)

    parameters = LoaderParameters(
        source=str(input),
        max_height=1200,
        sub_sampling=0.6
    )

    df: pd.DataFrame = loader.readMetadata(input, parameters)

    layout_parameters = LayoutParameters(
            screen_size=(width, height)
    )
    screens:list[Screen]  = solver.create_layout(df, layout_parameters)

    render_parameters = RenderParameters(
        output=str(out),
        max_screens=-1
    )
    renderer.render(loader, screens, render_parameters)

if __name__ == '__main__':
    command()