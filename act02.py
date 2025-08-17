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
    
    # --- Bring back the main inequality ---
    equation_final = MathTex(
        r"\alpha(G)", r"\leqslant", r"\text{evc}(G)", r"\leqslant", r"2\alpha(G)",
        font_size=72,
        color=BLACK
    )
    equation_final.move_to(ORIGIN)
    
    slide_obj.play(FadeIn(equation_final), run_time=1.5)
    slide_obj.next_slide()
    
    # --- First show right inequality as equality with "Example?" ---
    equation_right_eq = MathTex(
        r"\alpha(G)", r"\leqslant", r"\text{evc}(G)", r"=", r"2\alpha(G)",
        font_size=72,
        color=BLACK
    )
    equation_right_eq.move_to(ORIGIN)
    
    # Transform the right inequality to equality
    slide_obj.play(
        Transform(equation_final[3], equation_right_eq[3]),  # Change ≤ to =
        run_time=1
    )
    slide_obj.wait(0.5)
    
    # Add underbrace under evc(G) = 2α(G)
    right_part = VGroup(equation_final[2], equation_final[3], equation_final[4])
    underbrace_right = Brace(right_part, direction=DOWN, color=BLACK)
    
    # Add "Example?" text below the underbrace
    example_text = Text("Example?", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.32)
    example_text.next_to(underbrace_right, DOWN, buff=0.1)
    
    slide_obj.play(
        FadeIn(underbrace_right),
        FadeIn(example_text),
        run_time=1.5
    )

    slide_obj.next_slide()
    
    # Fade out the equation, underbrace, and text
    slide_obj.play(
        FadeOut(equation_final),
        FadeOut(underbrace_right),
        FadeOut(example_text),
        run_time=1
    )

    slide_obj.next_slide()

    # --- CONFIGURATION ---
    NUM_VERTICES = 12
    # Using 0-based indexing. Vertices 5 and 12 are unguarded.
    UNGUARDED_VERTICES = [4, 11]
    # Colors
    PATH_COLOR = BLACK
    VERTEX_COLOR = BLUE
    VULNERABLE_COLOR = ORANGE


    # --- HELPER FUNCTION FOR ATTACKS ---
    def perform_attack(v_idx_from, v_idx_to, path_graph, guard_locations):
        """Helper function to animate a single attack and guard move."""
        attacked_edge_tuple = (v_idx_from, v_idx_to) if v_idx_from < v_idx_to else (v_idx_to, v_idx_from)
        
        attacked_edge = path_graph.edges[attacked_edge_tuple]
        moving_guard = guard_locations[v_idx_from]
        target_position = path_graph.vertices[v_idx_to].get_center()

        # 1. Announce attack
        # attack_indicator = Arrow(
        #     start=attacked_edge.get_center() + UP,
        #     end=attacked_edge.get_center(),
        #     color=ATTACK_COLOR,
        #     buff=0.1
        # )
        # attack_text = Text("Attack!", color=ATTACK_COLOR, font="Heliotrope 3", font_size=100).scale(0.32).next_to(attack_indicator, UP)
        
        slide_obj.play(
            attacked_edge.animate.set_color(ATTACK_COLOR),
            run_time=0.5
        )
        slide_obj.wait(1)

        # 2. Move guard
        slide_obj.play(
            moving_guard.animate.move_to(target_position),
            run_time=0.5
        )
        
        # Update tracking
        guard_locations[v_idx_to] = moving_guard
        del guard_locations[v_idx_from]

        # 3. Cleanup
        slide_obj.play(
            attacked_edge.animate.set_color(PATH_COLOR)
        )

        slide_obj.wait(0.5)

    title = Text(f"A Path Graph on {NUM_VERTICES} Vertices", font="Heliotrope 3", font_size=100, color=BLACK).scale(0.32).to_edge(UP)
    slide_obj.play(Write(title))

    # Create a single horizontal line of vertices
    vertices = list(range(NUM_VERTICES))
    edges = [(i, i + 1) for i in range(NUM_VERTICES - 1)]
    
    # FIX: Manually define the layout for a linear path
    # The 'linear' layout string is not a valid option.
    layout_dict = {i: [i - (NUM_VERTICES - 1) / 2, 0, 0] for i in vertices}

    path_graph = Graph(
        vertices,
        edges,
        layout=layout_dict, # Use the manually created dictionary
        vertex_config={"color": VERTEX_COLOR, "radius": 0.15},
        edge_config={"color": PATH_COLOR, "stroke_width": 3},
    ).scale(0.9) # Scale the graph to fit comfortably

    slide_obj.play(Create(path_graph))
    slide_obj.next_slide()

    # --- SLIDE 2: ADD THE GUARDS ---
    slide_obj.play(FadeOut(title))
    slide2_title = Text(f"Place n-2 = {NUM_VERTICES-2} Guards", font="Heliotrope 3", font_size=100, color=BLACK).scale(0.32).to_edge(UP)
    slide_obj.play(Write(slide2_title))
    
    guards = Group()  # Use Group instead of VGroup for ImageMobjects
    guard_locations = {} 

    for i in range(NUM_VERTICES):
        if i not in UNGUARDED_VERTICES:
            guard = ImageMobject("security.png").scale(0.2)
            guard.move_to(path_graph.vertices[i].get_center())
            guards.add(guard)
            guard_locations[i] = guard

    slide_obj.play(FadeIn(guards, lag_ratio=0.1))
    slide_obj.next_slide()

    # --- SLIDE 3: ATTACK SEQUENCE - PHASE 1 (RIGHT TO LEFT) ---
    slide_obj.play(FadeOut(slide2_title))
    slide3_title = Text("Phase 1: Force Guards Away from the Gap", font="Heliotrope 3", font_size=100, color=BLACK).scale(0.32).to_edge(UP)
    slide_obj.play(Write(slide3_title))

    # Animate the first chain reaction, from right to left
    # Start from the guard at vertex 10 (index 10) and push towards vertex 5 (index 4)
    for v_idx in range(NUM_VERTICES - 2, UNGUARDED_VERTICES[0], -1):
        perform_attack(v_idx, v_idx + 1, path_graph, guard_locations)

    # Now edge (4,5) is exposed. The guard at vertex 3 automatically moves to vertex 4
    # to defend the exposed edge without needing an attack
    if 3 in guard_locations:
        moving_guard = guard_locations[3]
        target_position = path_graph.vertices[4].get_center()
        # Show the automatic movement
        auto_move_text = Text("This move is forced.", color=DEFEND_COLOR, font="Heliotrope 3", font_size=100).scale(0.27)
        auto_move_text.next_to(path_graph.vertices[3], UP*2)
        
        slide_obj.play(
            FadeIn(auto_move_text),
            moving_guard.animate.move_to(target_position),
            run_time=1.5
        )
        
        # Update tracking
        guard_locations[4] = moving_guard
        del guard_locations[3]
        
        slide_obj.play(FadeOut(auto_move_text))
    
    # --- SLIDE 4: ATTACK SEQUENCE - PHASE 2 (LEFT TO RIGHT) ---
    slide_obj.play(FadeOut(slide3_title))
    slide4_title = Text("Phase 2: Continue Forcing Guards on One Side", font="Heliotrope 3", font_size=100, color=BLACK).scale(0.32).to_edge(UP)
    slide_obj.play(Write(slide4_title))

    # Now continue with attacks on edges (2,3), (1,2), (0,1)
    perform_attack(2, 3, path_graph, guard_locations)
    perform_attack(1, 2, path_graph, guard_locations)
    perform_attack(0, 1, path_graph, guard_locations)
    perform_attack(4, 5, path_graph, guard_locations)
    perform_attack(3, 4, path_graph, guard_locations)
    perform_attack(2, 3, path_graph, guard_locations)
    perform_attack(1, 2, path_graph, guard_locations)
        

    # --- SLIDE 5: THE FINAL VULNERABLE EDGE ---
    slide_obj.play(FadeOut(slide4_title))
    slide5_title = Text("The Defender is Trapped.", font="Heliotrope 3", font_size=100, color=BLACK).scale(0.32).to_edge(UP)
    slide_obj.play(Write(slide5_title))

    # The final edge (0, 1) is now unguarded and cannot be defended.
    vulnerable_edge_tuple = (0, 1)
    vulnerable_edge = path_graph.edges[vulnerable_edge_tuple]

    # Final attack indicator
    final_attack_indicator = Arrow(
        start=vulnerable_edge.get_center() + UP,
        end=vulnerable_edge.get_center(),
        color=ATTACK_COLOR,
        buff=0.1
    )
    final_attack_text = Text("Final Attack!", color=ATTACK_COLOR, font="Heliotrope 3", font_size=100).scale(0.32).next_to(final_attack_indicator, UP)

    slide_obj.play(
        GrowArrow(final_attack_indicator),
        Write(final_attack_text)
    )
    slide_obj.play(vulnerable_edge.animate.set_color(VULNERABLE_COLOR).set_stroke(width=8))
    slide_obj.next_slide()

    # Indicate the two empty vertices
    empty_v1 = SurroundingRectangle(path_graph.vertices[0], color=VULNERABLE_COLOR)
    empty_v2 = SurroundingRectangle(path_graph.vertices[1], color=VULNERABLE_COLOR)
    
    vulnerable_text = Text("No guard can defend this edge.", color=VULNERABLE_COLOR, slant=ITALIC, font="Heliotrope 3", font_size=100).scale(0.25)
    vulnerable_text.next_to(path_graph, DOWN, buff=0.75)

    slide_obj.play(
        Create(empty_v1),
        Create(empty_v2),
        Write(vulnerable_text)
    )
    
    slide_obj.play(
        Flash(vulnerable_edge, color=RED, line_length=0.3, num_lines=20, time_width=1.5),
        Flash(empty_v1, color=RED, time_width=1.5),
        Flash(empty_v2, color=RED, time_width=1.5),
    )

    slide_obj.wait(2)