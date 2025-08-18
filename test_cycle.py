from manim import *
from manim_slides import Slide
from act03 import evc_upper_bound_tight

class TestCycle(Slide):
    def construct(self):
        self.camera.background_color = WHITE
        evc_upper_bound_tight(self)

if __name__ == "__main__":
    # Run with: manim -pql test_cycle.py TestCycle
    pass