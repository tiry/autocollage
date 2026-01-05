from acg.render import Renderer, RenderParameters, Screen
from acg.loader import ImageData
from acg.loader import Loader


class HtmlRenderer(Renderer):
     
    def render(self, loader:Loader, screens:list[Screen], parameters: RenderParameters) -> None:
        """Render the given screens to output."""

        html_content = "<html><body>\n"
        idx=0
        for screen in screens:
            print(f"Generate page with {len(screen.images)} rectangles")
            html_content += f"<h2>Page {idx}</h2>\n"
            html_content += '<div style="position: relative; width: {}px; height: {}px; border: 1px solid black;">\n'.format(screen.size[0], screen.size[1])

            for img in screen.images:
                rid = int(rect.rid)
                image_file = rects.loc[rid]['file']
                html_content += '<img src="{}" style="position: absolute; left: {}px; top: {}px; width: {}px; height: {}px;">\n'.format(
                    image_file, rect.x, rect.y, rect.width, rect.height)

            html_content += '</div>\n'
            idx += 1
            if idx >= 50:
                break

        html_content += "</body></html>"

        with open(f"{parameters.output}/output.html", "w") as f:
            f.write(html_content)    
