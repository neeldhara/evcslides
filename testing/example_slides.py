from manim import *
from manim_slides import Slide

class BasicManimSlides(Slide):
    def construct(self):
        # Slide 1: Title
        title = Text("Introduction to Manim Slides", font_size=48)
        subtitle = Text("Creating Beautiful Mathematical Animations", font_size=24)
        subtitle.next_to(title, DOWN)
        
        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(1)
        self.next_slide()  # Pause for slide transition
        
        # Clear the screen
        self.play(FadeOut(title), FadeOut(subtitle))
        
        # Slide 2: Basic Shapes
        slide2_title = Text("Basic Shapes", font_size=36)
        slide2_title.to_edge(UP)
        
        circle = Circle(radius=1, color=BLUE)
        square = Square(side_length=2, color=RED)
        triangle = Triangle(color=GREEN)
        
        circle.shift(LEFT * 3)
        triangle.shift(RIGHT * 3)
        
        self.play(Write(slide2_title))
        self.play(Create(circle), Create(square), Create(triangle))
        self.wait(1)
        self.next_slide()
        
        # Slide 3: Transformations
        self.play(FadeOut(slide2_title))
        slide3_title = Text("Transformations", font_size=36)
        slide3_title.to_edge(UP)
        self.play(Write(slide3_title))
        
        # Transform the square into a circle
        self.play(Transform(square, Circle(radius=1, color=YELLOW)))
        self.wait(0.5)
        
        # Move shapes around
        self.play(
            circle.animate.shift(UP * 2),
            square.animate.shift(DOWN * 2),
            triangle.animate.rotate(PI/2)
        )
        self.next_slide()
        
        # Clear for next slide
        self.play(
            FadeOut(circle),
            FadeOut(square),
            FadeOut(triangle),
            FadeOut(slide3_title)
        )
        
        # Slide 4: Mathematical Equations
        slide4_title = Text("Mathematical Equations", font_size=36)
        slide4_title.to_edge(UP)
        
        equation1 = MathTex(r"E = mc^2")
        equation2 = MathTex(r"\int_{-\infty}^{\infty} e^{-x^2} dx = \sqrt{\pi}")
        equation3 = MathTex(r"e^{i\pi} + 1 = 0")
        
        equation1.shift(UP)
        equation3.shift(DOWN)
        
        self.play(Write(slide4_title))
        self.play(Write(equation1))
        self.play(Write(equation2))
        self.play(Write(equation3))
        self.next_slide()
        
        # Slide 5: Animated Graph
        self.play(
            FadeOut(slide4_title),
            FadeOut(equation1),
            FadeOut(equation2),
            FadeOut(equation3)
        )
        
        slide5_title = Text("Animated Functions", font_size=36)
        slide5_title.to_edge(UP)
        
        # Create axes
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            x_length=6,
            y_length=4,
            axis_config={"color": BLUE},
        )
        
        # Create a sine wave
        sine_graph = axes.plot(lambda x: np.sin(2 * x), color=YELLOW)
        sine_label = axes.get_graph_label(sine_graph, label='\\sin(2x)')
        
        self.play(Write(slide5_title))
        self.play(Create(axes))
        self.play(Create(sine_graph), Write(sine_label))
        
        # Animate transformation to cosine
        self.next_slide(loop=True)  # Loop the following animation
        cosine_graph = axes.plot(lambda x: np.cos(2 * x), color=GREEN)
        self.play(Transform(sine_graph, cosine_graph), run_time=2)
        self.play(Transform(sine_graph, axes.plot(lambda x: np.sin(2 * x), color=YELLOW)), run_time=2)
        self.next_slide()  # End loop
        
        # Slide 6: Thank You
        self.play(FadeOut(slide5_title), FadeOut(axes), FadeOut(sine_graph), FadeOut(sine_label))
        
        thanks = Text("Thank You!", font_size=48, color=GOLD)
        info = Text("Created with Manim Community Edition", font_size=20)
        info.next_to(thanks, DOWN)
        
        self.play(GrowFromCenter(thanks))
        self.play(FadeIn(info))
        self.wait(2)
        
        # End presentation
        self.next_slide()