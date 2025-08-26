from manim import *
from manim_slides import Slide

def summary_slide(slide_obj):
    # Create a summary slide with a title and content
    
    # Define the five lines of text
    lines = [
        "EVC and EDS are a part of a growing family of eternal guarding games.",
        "Various structural and complexity questions open.",
        "EVC: membership in NP, characterizing Spartan graphs in general",
        "and parameterized algorithms",
        "EDS: characterizing Spartan graphs where",
        "the parameter is less than the clique covering number",
        "Infinite graphs: robust notions of measures of quality."
    ]
    
    # Create text objects for each line with fixed positions
    text_objects = []
    
    # Define fixed vertical positions for each line
    # Lines 2-3 are closer together (EVC lines)
    # Lines 4-5 are closer together (EDS lines)
    y_positions = [
        2.5,   # Line 0: EVC and EDS are a part...
        1.5,   # Line 1: Various structural...
        0.5,   # Line 2: EVC: membership in NP...
        0.0,   # Line 3: and parameterized algorithms (close to line 2)
        -0.8,  # Line 4: EDS: characterizing Spartan...
        -1.3,  # Line 5: the parameter is less... (close to line 4)
        -2.3   # Line 6: Infinite graphs...
    ]
    
    for i, line in enumerate(lines):
        text = Text(
            line,
            font="Heliotrope 3",
            font_size=100,
            color=BLACK
        ).scale(0.27)
        
        # Position each line at its designated y-coordinate
        # Using array notation to be explicit about positioning
        text.move_to([0, y_positions[i], 0])
        text_objects.append(text)
    x = 0
    # Animate each line fading in one after another
    for text in text_objects:
        x = x + 1
        
        slide_obj.play(FadeIn(text), run_time=1)
        if(x == 3 or x == 5):
            continue
        slide_obj.wait(0.5)
        slide_obj.next_slide()
    
    # Keep everything on screen for a moment
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Optionally fade out everything at the end
    slide_obj.play(*[FadeOut(text) for text in text_objects], run_time=1.5)
    slide_obj.wait(0.5)
    
    # Add the maps.png image, scaled to fill the canvas
    maps_image = ImageMobject("maps.png")
    
    # Scale the image to fit the canvas while maintaining aspect ratio
    # The canvas is typically 16:9 with dimensions roughly 14.2 x 8 units
    canvas_width = 14.2
    canvas_height = 8
    
    # Get the image's aspect ratio
    image_width = maps_image.width
    image_height = maps_image.height
    
    # Calculate scale factors for width and height
    width_scale = canvas_width / image_width
    height_scale = canvas_height / image_height
    
    # Use the smaller scale factor to maintain aspect ratio
    scale_factor = min(width_scale, height_scale) * 0.95  # 0.95 for a small margin
    
    maps_image.scale(scale_factor)
    maps_image.move_to(ORIGIN)  # Center the image
    
    # Fade in the image
    slide_obj.play(FadeIn(maps_image), run_time=1.5)
    slide_obj.wait(2)
    slide_obj.next_slide()
    
    # Fade out the image at the end
    slide_obj.play(FadeOut(maps_image), run_time=1)
    slide_obj.wait(0.5)
    
    # Display "Thank You" on the next slide
    thank_you_text = Text(
        "Thank You",
        font="Amsterdam",
        font_size=100,
        color=BLACK
    ).scale(0.9)
    thank_you_text.move_to(UP * 1.6)  # Move up to make room for attribution lines
    
    # Create attribution lines
    attribution_lines = [
        "Results about EVC on bipartite graphs were",
        "joint work with Saraswati Nanoti.",
        "Results about EDS on infinite graphs were joint work with",
        "Tiziana Calamoneri, Federico Corò,",
        "Saraswati Girish Nanoti and Giacomo Paesani.",
        "Claude helped with generating a lot of the code for these slides.",
        "Icons from Flaticon."
    ]
    
    attribution_texts = []
    
    # Fixed positions for 7 attribution lines with grouping
    # Lines 0-1 grouped tightly (EVC lines)
    # Lines 2-4 grouped tightly (EDS lines)
    y_positions = [
        -0.2,   # Line 0: Results about EVC...
        -0.5,   # Line 1: joint work with Saraswati (tight spacing)
        -1.0,   # Line 2: Results about EDS... (gap after EVC group)
        -1.3,   # Line 3: Tiziana Calamoneri... (tight spacing)
        -1.6,   # Line 4: Saraswati Girish... (tight spacing)
        -2.1,   # Line 5: Claude helped... (gap after EDS group)
        -2.5    # Line 6: Icons from Flaticon
    ]
    
    for i, line in enumerate(attribution_lines):
        text = Text(
            line,
            font="Heliotrope 3",
            font_size=100,
            color=BLACK
        ).scale(0.2)
        text.move_to([0, y_positions[i], 0])
        attribution_texts.append(text)
    
    # Create a group with all elements
    all_elements = VGroup(thank_you_text, *attribution_texts)
    
    # Fade in the thank you text first
    slide_obj.play(FadeIn(thank_you_text), run_time=1.5)
    slide_obj.wait(0.5)
    
    # Then fade in all attribution lines together
    slide_obj.play(*[FadeIn(text) for text in attribution_texts], run_time=1.5)
    slide_obj.wait(3)
    slide_obj.next_slide()
    
    # Fade out everything at the end
    slide_obj.play(FadeOut(all_elements), run_time=1)
    slide_obj.wait(0.5)