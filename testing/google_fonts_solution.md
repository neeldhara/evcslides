# Using Google Fonts with Manim-Fonts: Solution Guide

## The Issue

When you wrote `font=PoppinsFont` on line 13, you encountered an issue because:

1. **Variable naming mismatch**: You registered "Edu+NSW+ACT+Cursive" but named the variable `PoppinsFont`
2. **Font not actually Poppins**: The font being registered wasn't Poppins

## The Solution

The code works correctly when you:
1. Register the correct font name
2. Use consistent variable naming
3. Understand that the warnings are non-fatal

## Working Example

```python
from manim import *
from manim_fonts import *
from manim_slides import Slide

class Example(Slide):
    def construct(self):
        # Register Poppins font properly
        with RegisterFont("Poppins") as fonts:
            poppins_font = fonts[0]
        
        # Use the font in Text objects
        title = Text("Google Fonts Example", font_size=48, font=poppins_font)
        subtitle = Text("Using Custom Fonts in Manim Slides", font_size=24, font=poppins_font)
        subtitle.next_to(title, DOWN)

        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(1)
        self.next_slide()
```

## How manim-fonts Works

1. **Font Registration**: When you call `RegisterFont("FontName")`, it:
   - Downloads the font from Google Fonts if not cached
   - Stores it in `~/Library/Caches/Manim-Fonts/fonts/`
   - Temporarily registers it with the system
   - Returns the font name as a string

2. **Font Usage**: The registered font name is passed to Manim's `Text` object via the `font` parameter

3. **Warnings**: The warnings about fonts not being in the system list are non-fatal:
   - They occur because Manim checks against a static list of system fonts
   - The font still works because it's been dynamically registered
   - These warnings can be safely ignored

## Common Google Fonts to Use

```python
# Popular fonts that work well with Manim
fonts_to_try = [
    "Roboto",           # Clean, modern
    "Poppins",          # Rounded, friendly
    "Montserrat",       # Professional
    "Open Sans",        # Highly readable
    "Lato",             # Warm, friendly
    "Playfair Display", # Elegant, serif
    "Source Code Pro",  # Monospace for code
    "Raleway",          # Thin, elegant
    "Oswald",           # Bold, condensed
    "Merriweather"      # Serif, readable
]
```

## Best Practices

1. **Register fonts at the beginning** of your construct method
2. **Use descriptive variable names** that match the font being registered
3. **Store font references** if you'll use them multiple times
4. **Test with common fonts first** before trying exotic ones

## Troubleshooting

### Font Not Displaying Correctly
- Check the exact font name on Google Fonts
- Use spaces, not + signs (e.g., "Open Sans" not "Open+Sans")
- Some fonts may have limited character support

### Performance Issues
- Fonts are cached after first download
- Cache location: `~/Library/Caches/Manim-Fonts/fonts/`
- Clear cache if fonts seem corrupted

### Alternative Approach
If manim-fonts isn't working, you can use system fonts:
```python
# Use a font already installed on your system
text = Text("Hello", font="Arial")
```

## Complete Working Example

See `google_fonts_example.py` for a full working example with multiple fonts.

## Commands

```bash
# Render the presentation
manim-slides render google_fonts_example.py Example -ql

# Present the slides
manim-slides Example
```

The fonts will be automatically downloaded and cached on first use.