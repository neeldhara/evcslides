#!/usr/bin/env python3
"""
Test and demonstrate fonts that work with Manim
Creates a sample animation showing different fonts
"""

from manim import *
import subprocess

class FontShowcase(Scene):
    def construct(self):
        # List of fonts to test - these are commonly available on macOS
        fonts_to_test = [
            # System fonts
            ("Helvetica", "Default macOS font"),
            ("Helvetica Neue", "Modern Helvetica variant"),
            ("Arial", "Common sans-serif"),
            ("Times", "Classic serif"),
            ("Times New Roman", "Windows-compatible serif"),
            ("Courier", "Classic monospace"),
            ("Courier New", "Modern monospace"),
            ("Monaco", "macOS terminal font"),
            ("Menlo", "macOS code font"),
            
            # Apple SF fonts
            ("SF Pro Display", "Apple's display font"),
            ("SF Pro Text", "Apple's text font"),
            ("SF Mono", "Apple's monospace font"),
            
            # Common design fonts
            ("Avenir", "Clean sans-serif"),
            ("Avenir Next", "Updated Avenir"),
            ("Futura", "Geometric sans-serif"),
            ("Optima", "Humanist sans-serif"),
            ("Palatino", "Old-style serif"),
            ("Baskerville", "Transitional serif"),
            ("Georgia", "Web-safe serif"),
            ("Verdana", "Web-safe sans-serif"),
            
            # Fun/decorative fonts
            ("Chalkboard", "Casual handwriting"),
            ("Chalkduster", "Chalk-style font"),
            ("Marker Felt", "Marker pen style"),
            ("Brush Script MT", "Script font"),
            ("Zapfino", "Elegant script"),
            ("Comic Sans MS", "Casual font"),
            
            # Code/technical fonts
            ("JetBrains Mono", "Modern code font"),
            ("Source Code Pro", "Adobe code font"),
            ("Fira Code", "Code font with ligatures"),
            
            # Custom fonts you have
            ("Amsterdam", "Custom decorative font"),
            ("Proxima Nova", "Popular web font"),
            ("Heliotrope 3", "Custom font family"),
            
            # LaTeX/Math fonts
            ("Computer Modern", "LaTeX default"),
            ("STIX", "Scientific font"),
            ("Latin Modern Roman", "Modern LaTeX font"),
        ]
        
        # Title
        title = Text("Manim Font Showcase", font="Helvetica Neue", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        # Test each font
        working_fonts = []
        failed_fonts = []
        
        for font_name, description in fonts_to_test:
            try:
                # Try to create text with this font
                test_text = Text(f"{font_name}: Sample Text 123", font=font_name, font_size=36)
                working_fonts.append((font_name, description))
                
                # Show it briefly
                test_text.next_to(title, DOWN, buff=1)
                self.play(FadeIn(test_text), run_time=0.3)
                self.wait(0.2)
                self.play(FadeOut(test_text), run_time=0.3)
                
            except Exception as e:
                failed_fonts.append((font_name, str(e)))
        
        # Show summary
        self.clear()
        
        summary_title = Text("Working Fonts Summary", font="Helvetica Neue", font_size=42)
        summary_title.to_edge(UP)
        self.play(Write(summary_title))
        
        # Create a grid of working fonts
        font_grid = VGroup()
        for i, (font_name, desc) in enumerate(working_fonts[:12]):  # Show first 12
            font_example = Text(font_name, font=font_name, font_size=24)
            font_grid.add(font_example)
        
        font_grid.arrange_in_grid(rows=4, cols=3, buff=0.5)
        font_grid.next_to(summary_title, DOWN, buff=0.5)
        
        self.play(FadeIn(font_grid))
        self.wait(2)
        
        # Save results to file
        with open("manim_working_fonts.txt", "w") as f:
            f.write("FONTS THAT WORK WITH MANIM\n")
            f.write("=" * 50 + "\n\n")
            
            f.write(f"Total working fonts: {len(working_fonts)}\n")
            f.write(f"Total failed fonts: {len(failed_fonts)}\n\n")
            
            f.write("WORKING FONTS:\n")
            f.write("-" * 30 + "\n")
            for font_name, desc in working_fonts:
                f.write(f"✓ {font_name:<30} - {desc}\n")
            
            f.write("\n\nFAILED FONTS:\n")
            f.write("-" * 30 + "\n")
            for font_name, error in failed_fonts:
                f.write(f"✗ {font_name:<30}\n")
        
        print(f"\n✅ Successfully tested {len(working_fonts)} fonts")
        print(f"❌ Failed to load {len(failed_fonts)} fonts")
        print("\nResults saved to: manim_working_fonts.txt")


def get_font_families_from_fc_list():
    """Get clean font family names from fc-list"""
    try:
        result = subprocess.run(['fc-list', ':family', '-f', '%{family}\n'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        
        fonts = set()
        for line in result.stdout.strip().split('\n'):
            if line:
                # Clean up the font name
                font = line.strip()
                if font and not font.startswith('/'):
                    fonts.add(font)
        
        return sorted(fonts)
    except:
        return []


def create_font_reference():
    """Create a comprehensive font reference for Manim"""
    
    print("Creating Manim Font Reference...")
    print("=" * 60)
    
    # Get all system fonts
    all_fonts = get_font_families_from_fc_list()
    
    # Categories of fonts for Manim
    font_categories = {
        "Sans-Serif (Clean, Modern)": [
            "Helvetica", "Helvetica Neue", "Arial", "Avenir", "Avenir Next",
            "Futura", "Gill Sans", "Optima", "Verdana", "Trebuchet MS",
            "SF Pro Display", "SF Pro Text", "Proxima Nova", "Open Sans"
        ],
        "Serif (Traditional, Formal)": [
            "Times", "Times New Roman", "Georgia", "Palatino", "Baskerville",
            "Bodoni 72", "Didot", "Charter", "Hoefler Text", "Athelas",
            "Iowan Old Style", "New York"
        ],
        "Monospace (Code, Technical)": [
            "Courier", "Courier New", "Monaco", "Menlo", "SF Mono",
            "Andale Mono", "JetBrains Mono", "Source Code Pro", "Fira Code",
            "PT Mono", "iA Writer Mono"
        ],
        "Script/Handwriting": [
            "Brush Script MT", "Zapfino", "Snell Roundhand", "Chalkboard",
            "Chalkduster", "Marker Felt", "Bradley Hand", "SignPainter",
            "Savoye LET", "Apple Chancery"
        ],
        "Display/Decorative": [
            "Impact", "Copperplate", "Phosphate", "Trattatello",
            "Luminari", "Herculanum", "Party LET", "Academy Engraved LET",
            "Amsterdam", "Heliotrope"
        ],
        "Mathematical/Technical": [
            "STIX", "Computer Modern", "Latin Modern Roman", "Symbol",
            "Cambria Math"
        ]
    }
    
    # Check which categorized fonts are available
    available_by_category = {}
    for category, font_list in font_categories.items():
        available = [f for f in font_list if f in all_fonts]
        if available:
            available_by_category[category] = available
    
    # Write comprehensive reference
    with open("manim_font_reference.md", "w") as f:
        f.write("# Manim Font Reference for macOS\n\n")
        f.write("## Quick Start\n\n")
        f.write("```python\n")
        f.write("from manim import *\n\n")
        f.write("# Basic usage\n")
        f.write('text = Text("Your text", font="Helvetica")\n\n')
        f.write("# With size and color\n")
        f.write('text = Text("Your text", font="Arial", font_size=48, color=BLUE)\n\n')
        f.write("# Multiple fonts in one text\n")
        f.write('text = Text("Hello", font="Helvetica").next_to(\n')
        f.write('    Text("World", font="Times"), RIGHT\n')
        f.write(')\n')
        f.write("```\n\n")
        
        f.write("## Available Fonts by Category\n\n")
        
        for category, fonts in available_by_category.items():
            f.write(f"### {category}\n\n")
            for font in fonts:
                f.write(f"- `{font}`\n")
            f.write("\n")
        
        f.write("## Most Reliable Fonts\n\n")
        f.write("These fonts are almost guaranteed to work on macOS:\n\n")
        reliable = [
            "Helvetica", "Arial", "Times", "Times New Roman",
            "Courier", "Courier New", "Monaco", "Menlo",
            "Georgia", "Verdana", "Comic Sans MS", "Impact",
            "Trebuchet MS", "Palatino", "Optima"
        ]
        for font in reliable:
            if font in all_fonts:
                f.write(f"- `{font}`\n")
        
        f.write("\n## Custom Fonts You Have Installed\n\n")
        custom_fonts = [
            "Amsterdam", "JetBrains Mono", "Proxima Nova", 
            "Heliotrope", "PlaywriteGBS", "iA Writer Mono"
        ]
        f.write("These custom fonts were found in your ~/Library/Fonts:\n\n")
        for font in all_fonts:
            for custom in custom_fonts:
                if custom.lower() in font.lower():
                    f.write(f"- `{font}`\n")
                    break
        
        f.write("\n## Tips\n\n")
        f.write("1. **Default font**: If no font is specified, Manim uses the system default\n")
        f.write("2. **Font not working?**: Check exact spelling with `fc-list :family`\n")
        f.write("3. **Install new fonts**: Copy .ttf/.otf files to `~/Library/Fonts`\n")
        f.write("4. **LaTeX text**: Use `MathTex` or `Tex` for mathematical expressions\n")
        f.write("5. **Font variations**: Some fonts have variants like 'Bold', 'Italic' - specify the exact name\n")
        
        f.write("\n## Total Available Fonts\n\n")
        f.write(f"Your system has **{len(all_fonts)} font families** available.\n")
        f.write("Run `fc-list :family | sort | uniq` in terminal to see the complete list.\n")
    
    print(f"✅ Found {len(all_fonts)} font families")
    print("📄 Reference saved to: manim_font_reference.md")
    
    return all_fonts


if __name__ == "__main__":
    # Create the reference document
    fonts = create_font_reference()
    
    print("\n" + "=" * 60)
    print("QUICK FONT TEST")
    print("=" * 60)
    
    # Quick test of common fonts
    test_fonts = [
        "Helvetica", "Arial", "Times New Roman", "Courier New",
        "Monaco", "Georgia", "Verdana", "Comic Sans MS",
        "JetBrains Mono", "Amsterdam", "SF Pro Display"
    ]
    
    print("\nTesting common fonts with Manim...")
    working = []
    for font in test_fonts:
        try:
            # Try to create a Text object
            from manim import Text
            t = Text("Test", font=font)
            working.append(font)
            print(f"✓ {font}")
        except:
            print(f"✗ {font}")
    
    print(f"\n{len(working)}/{len(test_fonts)} fonts work with Manim")
    
    print("\n" + "=" * 60)
    print("To render the font showcase animation, run:")
    print("manim -pql test_manim_fonts.py FontShowcase")
    print("=" * 60)