from manim import *
from manim_fonts import *
from pathlib import Path
import os

# Let's find where the fonts are actually stored
cache_dir = Path.home() / "Library" / "Caches" / "Manim-Fonts" / "fonts"

print("Checking font cache...")
if cache_dir.exists():
    # Download Poppins first
    with RegisterFont("Poppins") as fonts:
        poppins_name = fonts[0]
        print(f"Registered font name: {poppins_name}")
    
    # Find Poppins directory
    for font_dir in cache_dir.iterdir():
        if font_dir.is_dir():
            font_files = list(font_dir.glob("*.ttf")) + list(font_dir.glob("*.otf"))
            for font_file in font_files:
                if "Poppins" in font_file.name:
                    print(f"Found Poppins font file: {font_file}")
                    print(f"Full path: {font_file.absolute()}")
                    
                    # Try using the font file path directly
                    class TestDirect(Scene):
                        def construct(self):
                            # Method 1: Try using the file path
                            text1 = Text("Testing Poppins with path", 
                                       font=str(font_file.absolute()),
                                       font_size=36)
                            self.add(text1)
                            self.wait(1)
                    
                    # Render it
                    print("\nTrying to render with font path...")
                    os.system(f"cd /Users/neeldhara/GitRepos/slides/evc && source venv/bin/activate && manim -ql test_font_path.py TestDirect")
                    break