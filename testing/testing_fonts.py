from manim import *
from manim_slides import Slide

class Example(Slide):
    def construct(self):
        title = Text("Google Fonts Example", font_size=48, font="Edu NSW ACT Cursive")
        subtitle = Text("Using Custom Fonts in Manim Slides", font_size=42, font="Amsterdam Skyline")
        subtitle.next_to(title, DOWN)
        
        myTemplate = TexTemplate()
        myTemplate.add_to_preamble(r"\usepackage{eulervm}")
        myTemplate2 = TexTemplate()
        myTemplate2.add_to_preamble(r"\usepackage{mathpazo}")
        tex1 = Tex(
            r"$x$",
            font_size=144,
        )
        tex2 = Tex(
            r"$x$",
            tex_template=myTemplate,
            font_size=144,
        )
        
        tex3 = Tex(
            r"$x$",
            tex_template=myTemplate2,
            font_size=144,
        )

        # Arrange the tex objects side by side
        tex1.shift(LEFT * 3)
        tex2.shift(ORIGIN)  # Center position
        tex3.shift(RIGHT * 3)

        self.add(tex1, tex2, tex3)
        self.wait(1)
        self.next_slide()
        self.play(FadeOut(tex1), FadeOut(tex2), FadeOut(tex3))
        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(1)
        self.next_slide()
        
        # Clear screen
        self.play(FadeOut(title), FadeOut(subtitle))
            