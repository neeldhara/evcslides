#!/usr/bin/env python3
"""
Script to list all fonts available to Manim on macOS
This checks fonts through multiple methods since Manim uses Pango/Cairo for text rendering
"""

import os
import subprocess
import sys
from pathlib import Path

# Try to import Manim
try:
    from manim import Text, config
    MANIM_AVAILABLE = True
except ImportError:
    MANIM_AVAILABLE = False
    print("Warning: Manim not imported. Some checks will be skipped.")

# Try to import Pango through gi
try:
    import gi
    gi.require_version('Pango', '1.0')
    from gi.repository import Pango
    import cairo
    PANGO_AVAILABLE = True
except ImportError:
    PANGO_AVAILABLE = False
    print("Warning: Pango not imported. Some checks will be skipped.")

def get_system_font_directories():
    """Get common font directories on macOS"""
    font_dirs = [
        "/System/Library/Fonts",
        "/Library/Fonts",
        os.path.expanduser("~/Library/Fonts"),
        "/System/Library/Assets/com_apple_MobileAsset_Font6",
        "/System/Library/Assets/com_apple_MobileAsset_Font7",
        "/usr/share/fonts",
        "/usr/local/share/fonts",
        "/opt/homebrew/share/fonts",  # Homebrew fonts on Apple Silicon
        "/usr/local/opt/*/share/fonts",  # Homebrew formula fonts
    ]
    
    # Filter to only existing directories
    existing_dirs = []
    for dir_path in font_dirs:
        if '*' in dir_path:
            # Handle glob patterns
            from glob import glob
            existing_dirs.extend([d for d in glob(dir_path) if os.path.isdir(d)])
        elif os.path.isdir(dir_path):
            existing_dirs.append(dir_path)
    
    return existing_dirs

def list_font_files():
    """List all font files in system font directories"""
    font_extensions = ['.ttf', '.otf', '.ttc', '.dfont', '.woff', '.woff2']
    font_files = {}
    
    for font_dir in get_system_font_directories():
        fonts_in_dir = []
        for root, dirs, files in os.walk(font_dir):
            for file in files:
                if any(file.lower().endswith(ext) for ext in font_extensions):
                    fonts_in_dir.append(file)
        if fonts_in_dir:
            font_files[font_dir] = sorted(fonts_in_dir)
    
    return font_files

def get_pango_fonts():
    """Get fonts available through Pango"""
    if not PANGO_AVAILABLE:
        return []
    
    font_map = Pango.cairo_font_map_get_default()
    font_families = []
    
    for family in font_map.list_families():
        family_name = family.get_name()
        font_families.append(family_name)
    
    return sorted(font_families)

def get_fc_list_fonts():
    """Get fonts using fc-list command (fontconfig)"""
    try:
        result = subprocess.run(['fc-list', ':family'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        
        # Parse the output to get unique font families
        fonts = set()
        for line in result.stdout.strip().split('\n'):
            if line:
                # fc-list output format: "family,family2:style=Regular"
                # We want just the family names
                families = line.split(':')[0].split(',')
                for family in families:
                    fonts.add(family.strip())
        
        return sorted(fonts)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []

def test_manim_fonts():
    """Test which fonts actually work with Manim's Text object"""
    if not MANIM_AVAILABLE:
        return []
    
    # Common font families to test
    test_fonts = [
        "Arial", "Helvetica", "Times New Roman", "Times", 
        "Courier", "Courier New", "Georgia", "Verdana",
        "Comic Sans MS", "Impact", "Trebuchet MS",
        "SF Pro Display", "SF Pro Text", "SF Mono",  # Apple fonts
        "Menlo", "Monaco", "Avenir", "Avenir Next",
        "Helvetica Neue", "Futura", "Optima", "Palatino",
        "Baskerville", "Didot", "Bodoni 72", "American Typewriter",
        "Chalkboard", "Chalkduster", "Marker Felt",
        "Zapfino", "Brush Script MT", "SignPainter",
        "Academy Engraved LET", "Party LET", "Savoye LET",
        "TeX Gyre Termes", "TeX Gyre Heros", "TeX Gyre Cursor",  # TeX fonts
        "Computer Modern", "Latin Modern Roman", "Latin Modern Sans",
        "DejaVu Sans", "DejaVu Serif", "DejaVu Sans Mono",
        "Liberation Sans", "Liberation Serif", "Liberation Mono",
        "Noto Sans", "Noto Serif", "Roboto", "Open Sans",
        "Source Code Pro", "Fira Code", "JetBrains Mono",
        "Cascadia Code", "IBM Plex Sans", "IBM Plex Mono"
    ]
    
    working_fonts = []
    for font in test_fonts:
        try:
            # Try to create a Text object with this font
            text = Text("Test", font=font)
            working_fonts.append(font)
        except:
            pass
    
    return working_fonts

def main():
    print("=" * 80)
    print("MANIM FONT AVAILABILITY REPORT")
    print("=" * 80)
    print()
    
    # 1. System font directories
    print("1. SYSTEM FONT DIRECTORIES:")
    print("-" * 40)
    font_dirs = get_system_font_directories()
    for dir_path in font_dirs:
        print(f"  • {dir_path}")
    print()
    
    # 2. Font files in system
    print("2. FONT FILES BY DIRECTORY:")
    print("-" * 40)
    font_files = list_font_files()
    total_files = 0
    for dir_path, files in font_files.items():
        print(f"\n  {dir_path}: ({len(files)} fonts)")
        # Show first 5 fonts as examples
        for i, file in enumerate(files[:5]):
            print(f"    - {file}")
        if len(files) > 5:
            print(f"    ... and {len(files) - 5} more")
        total_files += len(files)
    print(f"\n  Total font files found: {total_files}")
    print()
    
    # 3. Fonts from fc-list (fontconfig)
    print("3. FONTS FROM FONTCONFIG (fc-list):")
    print("-" * 40)
    fc_fonts = get_fc_list_fonts()
    if fc_fonts:
        print(f"  Found {len(fc_fonts)} font families:")
        # Group fonts by first letter for better readability
        grouped = {}
        for font in fc_fonts:
            first_letter = font[0].upper() if font else '?'
            if first_letter not in grouped:
                grouped[first_letter] = []
            grouped[first_letter].append(font)
        
        for letter in sorted(grouped.keys()):
            print(f"\n  [{letter}]")
            for font in grouped[letter]:
                print(f"    • {font}")
    else:
        print("  fc-list command not available or no fonts found")
    print()
    
    # 4. Fonts from Pango
    if PANGO_AVAILABLE:
        print("4. FONTS FROM PANGO/CAIRO:")
        print("-" * 40)
        pango_fonts = get_pango_fonts()
        print(f"  Found {len(pango_fonts)} font families through Pango")
        # Show a sample
        print("\n  Sample of available fonts:")
        for font in pango_fonts[:20]:
            print(f"    • {font}")
        if len(pango_fonts) > 20:
            print(f"    ... and {len(pango_fonts) - 20} more")
        print()
    
    # 5. Test Manim fonts
    if MANIM_AVAILABLE:
        print("5. FONTS TESTED WITH MANIM Text():")
        print("-" * 40)
        working_fonts = test_manim_fonts()
        print(f"  Successfully tested {len(working_fonts)} fonts with Manim:")
        for font in working_fonts:
            print(f"    ✓ {font}")
        print()
    
    # 6. Summary and recommendations
    print("=" * 80)
    print("SUMMARY & RECOMMENDATIONS:")
    print("=" * 80)
    print()
    print("Most reliable fonts for Manim on macOS:")
    print("  • Helvetica (default on macOS)")
    print("  • Arial")
    print("  • Times New Roman / Times")
    print("  • Courier / Courier New")
    print("  • SF Pro Display/Text (Apple's system fonts)")
    print("  • Monaco / Menlo (monospace)")
    print("  • Computer Modern (if LaTeX fonts installed)")
    print()
    print("To use a font in Manim:")
    print('  Text("Your text", font="Font Name")')
    print()
    print("To install more fonts:")
    print("  • Copy .ttf/.otf files to ~/Library/Fonts")
    print("  • Use Homebrew: brew install font-<name>")
    print("  • Install from Font Book app")
    print()
    
    # Export full list to file
    output_file = "manim_fonts_full_list.txt"
    with open(output_file, 'w') as f:
        f.write("COMPLETE FONT LIST FOR MANIM\n")
        f.write("=" * 80 + "\n\n")
        
        if fc_fonts:
            f.write("All available font families (from fontconfig):\n")
            f.write("-" * 40 + "\n")
            for font in fc_fonts:
                f.write(f"{font}\n")
        
        if PANGO_AVAILABLE and pango_fonts:
            f.write("\n\nAll Pango font families:\n")
            f.write("-" * 40 + "\n")
            for font in pango_fonts:
                f.write(f"{font}\n")
    
    print(f"Full font list exported to: {output_file}")

if __name__ == "__main__":
    main()