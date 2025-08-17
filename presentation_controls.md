# Presentation Controls for Manim-Slides

## Keyboard Shortcuts

### Navigation
- **→** (Right Arrow) or **Space**: Next slide
- **←** (Left Arrow): Previous slide
- **Home**: Go to first slide
- **End**: Go to last slide

### Playback Control
- **P**: Pause/Resume
- **R**: Restart current slide
- **Shift + R**: Restart presentation from beginning

### Display Options
- **F**: Toggle fullscreen
- **H**: Hide/Show mouse cursor
- **Q** or **Esc**: Quit presentation

## Your Presentation Structure

1. **Slide 1**: Title and subtitle introduction
2. **Slide 2**: Basic shapes demonstration (circle, square, triangle)
3. **Slide 3**: Shape transformations and movements
4. **Slide 4**: Mathematical equations (E=mc², integrals, Euler's identity)
5. **Slide 5**: Animated function graphs (sine/cosine with looping animation)
6. **Slide 6**: Thank you slide

## Tips for Presenting

- The looping animation on Slide 5 will continue until you press the next slide key
- Use pause (P) if you need to explain something in detail
- Press R to replay the current slide if someone missed something
- The presentation window can be resized or made fullscreen (F) for different display setups

## Troubleshooting

If the presentation doesn't start:
1. Make sure the virtual environment is activated: `source venv/bin/activate`
2. Ensure PyQt6 is installed: `pip install PyQt6`
3. Re-render if needed: `manim-slides render example_slides.py BasicManimSlides -ql`
4. Try running with verbose output: `manim-slides BasicManimSlides --verbose`