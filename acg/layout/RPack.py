
from rectpack import newPacker, PackingBin, PackingMode
import math
from PIL import Image
from pathlib import Path
from acg.Const import RES_UHD, RES_4K
from acg.layout import AutoLayout, Screen, LayoutParameters
from acg.loader import ImageData
import pandas as pd

def compute_target_bins(rects, bin_size=(4096, 2160), margin=120):
    total_area = rects['area'].sum()
    total_area_with_margin = total_area * (1 + margin / 100)
    num_bins = math.ceil(total_area_with_margin / (bin_size[0] * bin_size[1]))
    return num_bins

class BinPacker(AutoLayout):

    def create_layout(self, rects:pd.DataFrame, parameters: LayoutParameters) -> list[Screen]:
        bin_size = parameters.screen_size
        num_bins = compute_target_bins(rects, bin_size=bin_size)
        print(f"Target number of bins: {num_bins}")

        packer = newPacker(mode=PackingMode.Offline, rotation=False)

        packer.add_bin(bin_size[0], bin_size[1], num_bins)

        for idx, row in rects.iterrows():
            packer.add_rect(row['width'], row['height'], str(idx))

        packer.pack()

        screens: list[Screen] = []
        for page in packer:
            screen = Screen(size=bin_size, images=[])
            for rect in page:
                rid = int(rect.rid)
                screen.images.append(
                    ImageData(
                        source=rects.loc[rid]['source'],
                        width=rects.loc[rid]['width'],
                        height=rects.loc[rid]['height'],
                        scale=rects.loc[rid]['scale'],
                        left=rect.x,
                        top=rect.y
                    )
                )
            screens.append(screen)
        return screens
