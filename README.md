# Manim Slides Project

This project uses Manim Community Edition and Manim-Slides to create interactive mathematical presentations.

## Setup

The virtual environment has already been created with all necessary dependencies:
- Manim Community Edition
- Manim-Slides
- Manim-Fonts (for Google Fonts support)

To activate the virtual environment:
```bash
source venv/bin/activate
```

## Creating and Running Slides

### 1. Render the Slides

First, you need to render the animations:

```bash
manim-slides render example_slides.py BasicManimSlides
```

This will create the video files for your presentation.

### 2. Present the Slides

After rendering, you can present the slides:

```bash
manim-slides BasicManimSlides
```

This will open an interactive presentation window where you can:
- Use **arrow keys** or **space** to navigate between slides
- Press **q** to quit
- Press **f** for fullscreen
- Press **r** to restart the presentation

## Example Files

### `example_slides.py`
Demonstrates basic Manim features:
1. **Title Slide** - Introduction with text animations
2. **Basic Shapes** - Creating circles, squares, and triangles
3. **Transformations** - Animating shape transformations and movements
4. **Mathematical Equations** - Displaying LaTeX equations
5. **Animated Functions** - Plotting and animating mathematical functions
6. **Thank You Slide** - Closing slide with effects

### `google_fonts_example.py`
Demonstrates Google Fonts integration:
1. **Title with Custom Fonts** - Using Pacifico and Montserrat fonts
2. **Font Showcase** - Display of different Google Fonts
3. **Animated Typography** - Transitions between different fonts
4. **Code Example** - How to use fonts in your code
5. **Creative Typography** - Circular text arrangement with rotation
6. **Gradient Text** - Thank you slide with gradient colors

## Key Concepts

### Using `self.next_slide()`
- Creates a pause point between slides
- Allows viewer to control pacing
- Can be used with `loop=True` for looping animations

### Basic Workflow
```python
from manim import *
from manim_slides import Slide

class MyPresentation(Slide):
    def construct(self):
        # Create objects
        text = Text("Hello World")
        
        # Animate them
        self.play(Write(text))
        
        # Create slide break
        self.next_slide()
        
        # Continue with next slide
        self.play(FadeOut(text))
```

## Using Google Fonts

With `manim-fonts` installed, you can use any Google Font in your presentations:

```python
from manim import *
from manim_slides import Slide
from manim_fonts import *

class MyPresentation(Slide):
    def construct(self):
        # Register a Google Font
        with RegisterFont("Roboto") as fonts:
            roboto = fonts[0]
        
        # Use it in your text
        text = Text("Hello World!", font=roboto, font_size=48)
        self.play(Write(text))
        self.next_slide()
```

### Popular Google Fonts for Presentations
- **Roboto** - Clean and modern
- **Montserrat** - Professional and readable
- **Pacifico** - Fun and casual
- **Playfair Display** - Elegant and sophisticated
- **Source Code Pro** - Perfect for code snippets
- **Open Sans** - Highly readable
- **Lato** - Friendly and warm

### Rendering the Google Fonts Example
```bash
manim-slides render google_fonts_example.py GoogleFontsDemo -ql
manim-slides GoogleFontsDemo
```

## Creating Your Own Slides

1. Create a new Python file
2. Import `manim`, `manim_slides`, and optionally `manim_fonts`
3. Create a class that inherits from `Slide`
4. Define your animations in the `construct` method
5. Use `self.next_slide()` to create slide breaks
6. Render and present!

## Additional Resources

- [Manim Documentation](https://docs.manim.community/)
- [Manim-Slides Documentation](https://manim-slides.eertmans.be/)
- [Manim Gallery](https://docs.manim.community/en/stable/examples.html)
- [Manim-Fonts Documentation](https://pypi.org/project/manim-fonts/)
- [Google Fonts](https://fonts.google.com/)

## Tips

- Keep animations concise for better presentation flow
- Use `self.wait()` to control timing
- Test your slides frequently during development
- Use `--quality` flag when rendering for different quality options:
  - `-ql` for low quality (faster rendering)
  - `-qm` for medium quality
  - `-qh` for high quality
  - `-qk` for 4K quality