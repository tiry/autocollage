from acg.render import Renderer, RenderParameters, Screen
from acg.loader import ImageData
from acg.loader import Loader
from PIL import Image

class PicRenderer(Renderer):
    """Renderer for pictures."""
     
    def render(self, loader:Loader, screens:list[Screen], parameters: RenderParameters) -> None:
        """Render the given screens to output."""
        idx=0
        for screen in screens:

            output_path = parameters.output
            
            p_screen = Image.new("RGB", (screen.size[0], screen.size[1]), (255, 255, 255))

            for img in screen.images:
                print(img)
                image = loader.loadPicture(img)
                image = image.resize((img.width, img.height))
                p_screen.paste(image, (img.left, img.top))

            p_screen.save(f"{output_path}/output_page_{idx}.png")
            idx += 1
            if parameters.max_screens != -1 and idx >= parameters.max_screens:
                break
