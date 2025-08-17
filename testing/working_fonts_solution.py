from manim import *
from manim_slides import Slide
import os
import subprocess
from pathlib import Path

class WorkingFontsExample(Slide):
    """
    This example shows how to use system fonts that will actually render in the video.
    Unfortunately, manim-fonts doesn't properly embed Google Fonts on macOS.
    """
    def construct(self):
        # Use fonts that are actually installed on macOS
        system_fonts = {
            "serif": "Edu NSW ACT Cursive",           # Elegant serif font
            "sans": "Helvetica Neue",     # Clean sans-serif
            "mono": "Menlo",              # Monospace for code
            "fancy": "Marker Felt",       # Handwritten style
            "bold": "Impact",             # Bold, impactful
            "script": "Brush Script MT"   # Script/cursive style
        }
        
        # Slide 1: Title with different system fonts
        title = Text("Using System Fonts", font=system_fonts["serif"], font_size=48)
        subtitle = Text("A Practical Solution for macOS", font=system_fonts["sans"], font_size=24)
        subtitle.next_to(title, DOWN)
        
        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(1)
        self.next_slide()
        
        # Clear screen
        self.play(FadeOut(title), FadeOut(subtitle))
        
        # Slide 2: Font showcase
        showcase_title = Text("Font Showcase", font=system_fonts["bold"], font_size=42)
        showcase_title.to_edge(UP)
        
        texts = VGroup(
            Text("Georgia: Elegant Serif", font=system_fonts["serif"], font_size=28),
            Text("Helvetica: Clean Sans", font=system_fonts["sans"], font_size=28),
            Text("Menlo: for code", font=system_fonts["mono"], font_size=28),
            Text("Marker Felt: Fun!", font=system_fonts["fancy"], font_size=28),
            Text("Impact: BOLD", font=system_fonts["bold"], font_size=28),
            Text("Brush Script: Fancy", font=system_fonts["script"], font_size=28),
        ).arrange(DOWN, buff=0.3)
        
        self.play(Write(showcase_title))
        self.play(AnimationGroup(*[Write(text) for text in texts], lag_ratio=0.1))
        self.wait(2)
        self.next_slide()


class InstallGoogleFonts(Scene):
    """
    Alternative: Install Google Fonts locally on macOS
    This shows how to properly install fonts so they work with Manim
    """
    def construct(self):
        instructions = VGroup(
            Text("How to Use Google Fonts with Manim on macOS", font_size=36),
            Text("", font_size=24),  # Empty line for spacing
            Text("Option 1: Download and Install Manually", font_size=28, color=BLUE),
            Text("1. Go to fonts.google.com", font_size=20),
            Text("2. Download the font (e.g., Poppins)", font_size=20),
            Text("3. Double-click the .ttf files to install", font_size=20),
            Text("4. Use the exact font name in Manim", font_size=20),
            Text("", font_size=24),  # Empty line for spacing
            Text("Option 2: Use Homebrew", font_size=28, color=GREEN),
            Text("brew tap homebrew/cask-fonts", font_size=20, font="Menlo"),
            Text("brew install --cask font-poppins", font_size=20, font="Menlo"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        
        instructions.move_to(ORIGIN)
        
        self.play(Write(instructions[0]))
        self.wait(0.5)
        for line in instructions[1:]:
            self.play(FadeIn(line, shift=DOWN*0.2), run_time=0.5)
        self.wait(2)


def check_installed_fonts():
    """
    Check which fonts are available on the system
    """
    import manimpango
    fonts = manimpango.list_fonts()

    print(fonts)
    
    # Common Google Fonts that might be installed
    google_fonts = ["Edu NSW ACT Cursive", "Roboto", "Open Sans", "Lato", "Montserrat", "Poppins", "Raleway"]
    
    print("Checking for installed Google Fonts:")
    for font in google_fonts:
        if any(font.lower() in f.lower() for f in fonts):
            print(f"✓ {font} is installed")
        else:
            print(f"✗ {font} is NOT installed")
    
    print("\nRecommended system fonts for macOS:")
    recommended = ["Georgia", "Helvetica Neue", "Menlo", "Marker Felt", "Impact", "Brush Script MT"]
    for font in recommended:
        if any(font.lower() in f.lower() for f in fonts):
            print(f"✓ {font} is available")


if __name__ == "__main__":
    # Check what fonts are available
    check_installed_fonts()
    
    print("\n" + "="*50)
    print("To render the working example:")
    print("manim-slides render working_fonts_solution.py WorkingFontsExample -ql")
    print("\nTo see installation instructions:")
    print("manim -ql working_fonts_solution.py InstallGoogleFonts")