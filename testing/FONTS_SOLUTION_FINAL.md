# Google Fonts with Manim on macOS - Complete Solution

## The Problem

**manim-fonts doesn't properly embed Google Fonts in rendered videos on macOS**. While the fonts appear to register (no errors), they don't actually render in the final video - you'll see the default font instead.

## Root Causes

1. **Font embedding issue**: manim-fonts downloads fonts but doesn't properly integrate them with Cairo/Pango rendering on macOS
2. **System font list**: Manim uses system fonts through Pango, and dynamically registered fonts aren't properly added to this list
3. **Platform-specific**: This issue is specific to macOS; Linux systems may work differently

## Working Solutions

### Solution 1: Use System Fonts (Recommended for Quick Results)

```python
from manim import *
from manim_slides import Slide

class WorkingFontsExample(Slide):
    def construct(self):
        # Use fonts that are actually installed on macOS
        system_fonts = {
            "serif": "Georgia",           # Elegant serif font
            "sans": "Helvetica Neue",     # Clean sans-serif
            "mono": "Menlo",              # Monospace for code
            "fancy": "Marker Felt",       # Handwritten style
            "bold": "Impact",             # Bold, impactful
            "script": "Brush Script MT"   # Script/cursive style
        }
        
        title = Text("Using System Fonts", font=system_fonts["serif"], font_size=48)
        self.play(Write(title))
        self.next_slide()
```

**Available System Fonts on macOS:**
- Georgia (serif)
- Helvetica Neue (sans-serif)
- Menlo (monospace)
- Marker Felt (handwritten)
- Impact (bold)
- Brush Script MT (script)
- Times New Roman (classic serif)
- Arial (classic sans-serif)
- Courier New (classic monospace)

### Solution 2: Install Google Fonts Locally

#### Option A: Manual Installation
1. Go to [fonts.google.com](https://fonts.google.com)
2. Download your desired font (e.g., Poppins)
3. Unzip the downloaded file
4. Double-click each .ttf file to install
5. Restart your terminal/IDE
6. Use the exact font name in Manim:

```python
# After installing Poppins locally
text = Text("Hello World", font="Poppins", font_size=48)
```

#### Option B: Using Homebrew (Automated)
```bash
# Add the fonts tap
brew tap homebrew/cask-fonts

# Install specific Google Fonts
brew install --cask font-poppins
brew install --cask font-roboto
brew install --cask font-montserrat
brew install --cask font-open-sans
```

Then use in Manim:
```python
text = Text("Hello", font="Poppins", font_size=48)  # Works after installation!
```

### Solution 3: Font Verification Script

Use this script to check which fonts are available:

```python
import manimpango

def check_fonts():
    fonts = manimpango.list_fonts()
    
    # Check for specific fonts
    check_list = ["Poppins", "Roboto", "Georgia", "Helvetica"]
    
    for font in check_list:
        if any(font.lower() in f.lower() for f in fonts):
            print(f"✓ {font} is available")
        else:
            print(f"✗ {font} is NOT available")
    
    return fonts

available_fonts = check_fonts()
```

## Why manim-fonts Doesn't Work on macOS

1. **Temporary Registration**: manim-fonts registers fonts temporarily in memory, but Cairo/Pango (which Manim uses for rendering) doesn't see these temporary registrations on macOS

2. **Font Cache**: macOS has strict font caching that doesn't update for temporarily registered fonts

3. **Rendering Pipeline**: The rendering pipeline on macOS requires fonts to be properly installed in system directories

## Best Practices

1. **For Production**: Install fonts locally using Homebrew or manual installation
2. **For Quick Prototypes**: Use system fonts that are guaranteed to work
3. **For Cross-Platform**: Test on the target platform or use commonly available fonts
4. **Font Names**: Always use the exact font name as it appears in the system

## Testing Your Setup

1. Check available fonts:
```bash
python working_fonts_solution.py
```

2. Render with system fonts:
```bash
manim-slides render working_fonts_solution.py WorkingFontsExample -ql
```

3. View the presentation:
```bash
manim-slides WorkingFontsExample
```

## Summary

- **manim-fonts doesn't work properly on macOS** for embedding fonts in videos
- **Use system fonts** for immediate results
- **Install Google Fonts locally** for using specific fonts
- **Verify font availability** before using them in your animations

The fonts will display correctly in the rendered video only if they're properly installed on your system.