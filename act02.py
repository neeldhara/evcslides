from manim import *
from manim_slides import Slide

# --- Configuration for colors and styles ---
GUARD_COLOR = "#F59E47"      # Orange for stars
NODE_COLOR = "#5899DA"       # Blue for circles
ATTACK_COLOR = "#D76969"     # Red for the attacked edge
DEFEND_COLOR = "#60A472"     # Green for the defended edge
CAPTION_COLOR = WHITE
DEFAULT_FONT_SIZE = 36


def evc_inequality(slide_obj):
    """Display the EVC inequality equation with progressive highlighting"""
    
    # Create the full equation as a LaTeX object
    equation = MathTex(
        r"\alpha(G)", r"\leqslant", r"\text{evc}(G)", r"\leqslant", r"2\alpha(G)",
        font_size=72,
        color=BLACK
    )
    equation.move_to(ORIGIN)
    
    # Display the equation
    slide_obj.play(FadeIn(equation))
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Highlight the left inequality in green
    slide_obj.play(
        equation[0].animate.set_color(DEFEND_COLOR),  # α(G)
        equation[1].animate.set_color(DEFEND_COLOR),  # ≤
        equation[2].animate.set_color(DEFEND_COLOR),  # evc(G)
        run_time=1.5
    )
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Reset left inequality to black and highlight right inequality in green
    slide_obj.play(
        equation[0].animate.set_color(BLACK),
        equation[1].animate.set_color(BLACK),
        equation[3].animate.set_color(ATTACK_COLOR),  # ≤
        equation[2].animate.set_color(ATTACK_COLOR),  # Keep evc(G) highlighted
        equation[4].animate.set_color(ATTACK_COLOR),  # 2α(G)
        run_time=1.5
    )
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Optional: fade out the equation
    slide_obj.play(FadeOut(equation))
    
    # --- Maximum Matching Visualization ---
    # Create blue nodes for the matching (10 nodes total, 5 horizontal pairs)
    blue_nodes = VGroup()
    matching_edges = VGroup()
    
    # Create 5 horizontal pairs of blue nodes
    y_positions = [2, 1, 0, -1, -2]  # Vertical positions for each pair
    
    for y_pos in y_positions:
        # Left node of the pair
        left_node = Circle(radius=0.2, fill_color=NODE_COLOR, fill_opacity=1, stroke_color=NODE_COLOR)
        left_node.move_to([-3, y_pos, 0])
        
        # Right node of the pair
        right_node = Circle(radius=0.2, fill_color=NODE_COLOR, fill_opacity=1, stroke_color=NODE_COLOR)
        right_node.move_to([-1.5, y_pos, 0])
        
        blue_nodes.add(left_node, right_node)
        
        # Create horizontal edge connecting the pair
        edge = Line(
            left_node.get_center(),
            right_node.get_center(),
            stroke_color=BLACK,
            stroke_width=2
        )
        matching_edges.add(edge)
    
    # Create the right grid of gray/green nodes (4x5 = 20 nodes)
    right_nodes = VGroup()
    for row in range(5):
        for col in range(4):
            node = Circle(
                radius=0.2,
                fill_color="#A8C4B8",  # Light green/gray color
                fill_opacity=0.8,
                stroke_color="#A8C4B8"
            )
            node.move_to([2.5 + col * 0.8, 2 - row, 0])
            right_nodes.add(node)
    
    # Create the curly brace (covering all blue nodes)
    brace = Brace(blue_nodes, direction=LEFT, color=BLACK)
    brace.shift(LEFT * 0.3)
    
    # Create the "maximum matching" label
    label = Text("maximum\nmatching", font_size=100, color=BLACK, font="Heliotrope 3").scale(0.32)
    label.next_to(brace, LEFT, buff=0.2)
    
    # Animate the scene - edges first, then nodes on top
    slide_obj.play(
        FadeIn(matching_edges),
        FadeIn(blue_nodes),
        FadeIn(right_nodes),
        run_time=2
    )
    slide_obj.wait(0.5)
    
    slide_obj.play(
        FadeIn(brace),
        FadeIn(label),
        run_time=1
    )
    slide_obj.wait(2)
    slide_obj.next_slide()
    
    # Fade out everything
    slide_obj.play(
        FadeOut(matching_edges),
        FadeOut(blue_nodes),
        FadeOut(right_nodes),
        FadeOut(brace),
        FadeOut(label),
        run_time=1
    )