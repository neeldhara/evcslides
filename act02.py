from manim import *
from manim_slides import Slide

# --- Configuration for colors and styles ---
GUARD_COLOR = "#F59E47"      # Orange for stars
NODE_COLOR = "#5899DA"       # Blue for circles
ATTACK_COLOR = "#D76969"     # Red for the attacked edge
DEFEND_COLOR = "#60A472"     # Green for the defended edge
CAPTION_COLOR = BLACK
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
        left_node.move_to([-3.5, y_pos, 0])  # Shifted left from -3 to -3.5
        
        # Right node of the pair
        right_node = Circle(radius=0.2, fill_color=NODE_COLOR, fill_opacity=1, stroke_color=NODE_COLOR)
        right_node.move_to([-2, y_pos, 0])  # Shifted left from -1.5 to -2
        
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
                fill_opacity=1,
                stroke_color="#A8C4B8"
            )
            node.move_to([1 + col * 0.8, 2 - row, 0])  # Shifted left from 1.5 to 1
            right_nodes.add(node)
    
    # Create the left curly brace (covering all blue nodes)
    left_brace = Brace(blue_nodes, direction=LEFT, color=BLACK)
    left_brace.shift(LEFT * 0.3)
    
    # Create the "maximum matching" label
    left_label = Text("maximum\nmatching", font_size=100, color=BLACK, font="Heliotrope 3").scale(0.32)
    left_label.next_to(left_brace, LEFT, buff=0.2)
    
    # Create the right curly brace (covering all green nodes)
    right_brace = Brace(right_nodes, direction=RIGHT, color=BLACK)
    right_brace.shift(RIGHT * 0.3)
    
    # Create the "independent set" label
    right_label = Text("independent\nset", font_size=100, color=BLACK, font="Heliotrope 3").scale(0.32)
    right_label.next_to(right_brace, RIGHT, buff=0.2)
    
    # Animate the scene - edges first, then nodes on top
    slide_obj.play(
        FadeIn(matching_edges),
        FadeIn(blue_nodes),
        FadeIn(right_nodes),
        run_time=2
    )
    slide_obj.wait(0.5)
    
    slide_obj.play(
        FadeIn(left_brace),
        FadeIn(left_label),
        FadeIn(right_brace),
        FadeIn(right_label),
        run_time=1
    )
    slide_obj.wait(2)
    slide_obj.next_slide()
    
    # --- Add guards on all blue vertices ---
    guards_list = []  # Use a list to track individual guards
    guards_group = Group()  # Group for animation
    for node in blue_nodes:
        guard = ImageMobject("security.png").scale(0.2)
        guard.move_to(node.get_center())
        guards_list.append(guard)
        guards_group.add(guard)
    
    slide_obj.play(FadeIn(guards_group), run_time=1.5)
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # --- Add diagonal edge between second and third pairs ---
    # Edge from left node of second pair (index 2) to right node of third pair (index 5)
    diagonal_edge = Line(
        blue_nodes[2].get_center(),  # Left node of second pair
        blue_nodes[5].get_center(),  # Right node of third pair
        stroke_color=BLACK,
        stroke_width=2
    )
    diagonal_edge.z_index = -1  # Place behind nodes
    
    slide_obj.play(FadeIn(diagonal_edge), run_time=1)
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Make the diagonal edge red (attack)
    slide_obj.play(diagonal_edge.animate.set_color(ATTACK_COLOR), run_time=1)
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Swap guards between the two connected nodes
    # Guard from node 2 (left of second pair) to node 5 (right of third pair)
    # Guard from node 5 to node 2
    guard_2 = guards_list[2].copy()
    guard_5 = guards_list[5].copy()
    
    # Remove original guards
    slide_obj.remove(guards_list[2], guards_list[5])
    
    # Animate the swap
    slide_obj.play(
        guard_2.animate.move_to(blue_nodes[5].get_center()),
        guard_5.animate.move_to(blue_nodes[2].get_center()),
        diagonal_edge.animate.set_color(DEFEND_COLOR),
        run_time=2
    )
    
    # Update guard positions
    guards_list[2] = guard_5
    guards_list[5] = guard_2
    
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Make the diagonal edge disappear
    slide_obj.play(FadeOut(diagonal_edge), run_time=1)
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    # --- Now add the arched edge in red ---
    # Create an arched edge from top-left blue node to a vertex in the first row of gray nodes
    start_point = blue_nodes[0].get_center()  # Top-left blue node
    end_point = right_nodes[2].get_center()  # Third gray node in first row (index 2)
    
    # Create a curved path using ArcBetweenPoints with negative angle to arch upwards
    arched_edge = ArcBetweenPoints(
        start_point,
        end_point,
        angle=-TAU/6,  # Negative angle to curve upwards
        color=ATTACK_COLOR,
        stroke_width=3
    )
    
    # Move the arched edge to the back (bottom layer)
    arched_edge.z_index = -1
    
    slide_obj.play(FadeIn(arched_edge), run_time=1.5)
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # --- Animate guard movements ---
    # Move guard from top-left blue node (index 0) to bottom-right gray node
    moving_guard_1 = guards_list[0].copy()
    
    # Move guard from top-right blue node (index 1) to now-empty top-left blue node
    moving_guard_2 = guards_list[1].copy()
    
    # Create path for first guard (along the arched edge)
    path_1 = arched_edge
    
    # Create path for second guard (from right to left node of top pair)
    path_2 = Line(blue_nodes[1].get_center(), blue_nodes[0].get_center())
    
    # Remove original guards that will move
    slide_obj.remove(guards_list[0], guards_list[1])
    
    # Animate both movements simultaneously
    slide_obj.play(
        MoveAlongPath(moving_guard_1, path_1),
        MoveAlongPath(moving_guard_2, path_2),
        arched_edge.animate.set_color(DEFEND_COLOR),
        run_time=2.5
    )
    
    # Update guard positions in list
    guards_list[0] = moving_guard_2  # Top-left now has guard from top-right
    guards_list[1] = None  # Top-right is now empty
    
    # Position the guard that moved to the gray node
    moving_guard_1.move_to(end_point)
    
    slide_obj.wait(2)
    slide_obj.next_slide()
    
    # --- Add final edge from top-right blue to bottom-left gray ---
    # Edge from right node of first pair (index 1) to bottom-left gray node (index 16)
    final_edge = Line(
        blue_nodes[1].get_center(),  # Right node of top pair
        right_nodes[16].get_center(),  # Bottom-left gray node (row 5, col 1)
        stroke_color=BLACK,
        stroke_width=2
    )
    final_edge.z_index = -1  # Place behind nodes
    
    slide_obj.play(FadeIn(final_edge), run_time=1)
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Make the final edge red
    slide_obj.play(final_edge.animate.set_color(ATTACK_COLOR), run_time=1)
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Make it blink and disappear
    slide_obj.play(
        final_edge.animate.set_opacity(0.3),
        run_time=0.3
    )
    slide_obj.play(
        final_edge.animate.set_opacity(1),
        run_time=0.3
    )
    slide_obj.play(
        final_edge.animate.set_opacity(0.3),
        run_time=0.3
    )
    slide_obj.play(
        final_edge.animate.set_opacity(1),
        run_time=0.3
    )
    slide_obj.play(FadeOut(final_edge), run_time=0.5)
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    # Fade out everything
    slide_obj.play(
        FadeOut(matching_edges),
        FadeOut(blue_nodes),
        FadeOut(right_nodes),
        FadeOut(arched_edge),
        *[FadeOut(g) for g in guards_list if g is not None],
        FadeOut(moving_guard_1),
        FadeOut(left_label),
        FadeOut(left_brace),
        FadeOut(right_label),
        FadeOut(right_brace),
        run_time=1.5
    )
    
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
