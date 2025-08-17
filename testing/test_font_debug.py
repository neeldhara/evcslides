from manim import *
from manim_fonts import *
import manimpango

# First, let's see what fonts are available in the system
print("Available system fonts:")
available_fonts = manimpango.list_fonts()
print(f"Total fonts available: {len(available_fonts)}")

# Let's check if any Google fonts are in there
google_font_names = ["Roboto", "Poppins", "Montserrat", "Open Sans", "Lato"]
for font_name in google_font_names:
    matching = [f for f in available_fonts if font_name.lower() in f.lower()]
    if matching:
        print(f"Found {font_name}: {matching}")

# Now let's try registering a font and see what happens
print("\n--- Testing Font Registration ---")
with RegisterFont("Poppins") as fonts:
    poppins_font = fonts[0]
    print(f"Registered font: {poppins_font}")
    print(f"Font type: {type(poppins_font)}")
    
    # Check if the font is now in the list
    available_after = manimpango.list_fonts()
    print(f"Total fonts after registration: {len(available_after)}")
    
    # Check if Poppins is now available
    poppins_matches = [f for f in available_after if "poppins" in f.lower()]
    print(f"Poppins matches after registration: {poppins_matches}")

# Alternative approach - try using the font file path directly
print("\n--- Alternative Approach ---")
import os
from pathlib import Path

# Check manim-fonts cache directory
cache_dir = Path.home() / "Library" / "Caches" / "Manim-Fonts" / "fonts"
if cache_dir.exists():
    print(f"Cache directory exists: {cache_dir}")
    # List all font directories
    font_dirs = [d for d in cache_dir.iterdir() if d.is_dir()]
    print(f"Found {len(font_dirs)} font directories")
    for font_dir in font_dirs[:5]:  # Show first 5
        print(f"  - {font_dir.name}")
        # Check for font files
        font_files = list(font_dir.glob("*.ttf")) + list(font_dir.glob("*.otf"))
        if font_files:
            print(f"    Font files: {[f.name for f in font_files[:3]]}")