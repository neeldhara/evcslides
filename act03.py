from manim import *
from manim_slides import Slide

# --- Configuration for colors and styles ---
GUARD_COLOR = "#F59E47"      # Orange for stars
NODE_COLOR = "#5899DA"       # Blue for circles
ATTACK_COLOR = "#D76969"     # Red for the attacked edge
DEFEND_COLOR = "#60A472"     # Green for the defended edge
CAPTION_COLOR = BLACK
DEFAULT_FONT_SIZE = 36

def evc_lower_bound_tight(slide_obj):
       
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
        r"\alpha(G)", r"=", r"\text{evc}(G)", r"\leqslant", r"2\alpha(G)",
        font_size=72,
        color=BLACK
    )
    equation_right_eq.move_to(ORIGIN)
    
    # Transform the right inequality to equality
    slide_obj.play(
        Transform(equation_final[1], equation_right_eq[1]),  # Change ≤ to =
        run_time=1
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    # Add underbrace under evc(G) = 2α(G)
    right_part = VGroup(equation_final[0], equation_final[1], equation_final[2])
    underbrace_right = Brace(right_part, direction=DOWN, color=BLACK)
    
    # Add "Example?" text below the underbrace
    example_text = Text("Spartan", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.32)
    example_text.next_to(underbrace_right, DOWN, buff=0.1)
    
    slide_obj.play(
        FadeIn(underbrace_right),
        FadeIn(example_text),
        run_time=1.5
    )

    slide_obj.next_slide()

    # --- Create a cycle with 22 vertices and guards on alternating vertices ---
    NUM_VERTICES = 22
    
    # Create vertices for the cycle
    vertices = list(range(NUM_VERTICES))
    edges = [(i, (i + 1) % NUM_VERTICES) for i in range(NUM_VERTICES)]
    
    # Create a rectangular layout for the cycle
    # We'll arrange the 22 vertices in a rectangular pattern
    layout_dict = {}
    
    # Create a rectangular cycle with proper distribution
    # Top: 8 vertices, Right: 3 vertices, Bottom: 8 vertices, Left: 3 vertices
    # Total = 8 + 3 + 8 + 3 = 22 vertices
    
    width = 12  # Width of the rectangle
    height = 5  # Height of the rectangle
    
    positions = []
    
    # Top edge (8 vertices)
    for i in range(8):
        x = -width/2 + i * (width/7)
        positions.append([x, height/2, 0])
    
    # Right edge (3 vertices, excluding corners)
    for i in range(1, 4):
        y = height/2 - i * (height/4)
        positions.append([width/2, y, 0])
    
    # Bottom edge (8 vertices, going right to left)
    for i in range(8):
        x = width/2 - i * (width/7)
        positions.append([x, -height/2, 0])
    
    # Left edge (3 vertices, excluding corners)
    for i in range(1, 4, 1):
        y = -height/2 + i * (height/4)
        positions.append([-width/2, y, 0])
    
    # Assign positions to vertices
    for i in range(NUM_VERTICES):
        layout_dict[i] = positions[i]
    
    # Create the cycle graph
    cycle_graph = Graph(
        vertices,
        edges,
        layout=layout_dict,
        vertex_config={"color": NODE_COLOR, "radius": 0.15},
        edge_config={"color": BLACK, "stroke_width": 3},
    ).scale(0.9)
    
    # Display the cycle
    slide_obj.play(Create(cycle_graph))
    slide_obj.next_slide()
    
    # Add guards on alternating vertices (every other vertex)
    guards = Group()
    guard_locations = {}
    
    for i in range(0, NUM_VERTICES, 2):  # Place guards on even-indexed vertices
        guard = ImageMobject("security.png").scale(0.2)
        guard.move_to(cycle_graph.vertices[i].get_center())
        guards.add(guard)
        guard_locations[i] = guard
    
    # Add title
    title = Text(f"Cycles are examples of Spartan Graphs",
                 font="Heliotrope 3", font_size=100, color=BLACK).scale(0.25).to_edge(UP)
    
    slide_obj.play(
        Write(title),
        FadeIn(guards, lag_ratio=0.1)
    )
    slide_obj.next_slide()
    
    # --- ATTACK AND DEFENSE SEQUENCE ---
    # Attack an edge between vertices 1 and 2 (where vertex 1 is unguarded)
    attack_edge_idx = (1, 2)
    attacked_edge = cycle_graph.edges[attack_edge_idx]
    
    # Update title
    slide_obj.play(FadeOut(title))
    
    # Highlight the attacked edge
    slide_obj.play(
        attacked_edge.animate.set_color(ATTACK_COLOR).set_stroke(width=6),
        run_time=1
    )
    slide_obj.next_slide()
    
    # Guard at vertex 2 moves to vertex 1 to defend
    
    moving_guard = guard_locations[2]
    target_position = cycle_graph.vertices[1].get_center()
    
    slide_obj.play(
        moving_guard.animate.move_to(target_position),
        attacked_edge.animate.set_color(DEFEND_COLOR),
        run_time=1.5
    )
    
    # Update guard locations
    guard_locations[1] = moving_guard
    del guard_locations[2]
    
    slide_obj.next_slide()
    
    # Now all other guards move in the same direction (counterclockwise) to restore vertex cover
    
    # Create list of guard movements (all move counterclockwise by 1 vertex position)
    # The cycle vertices are numbered: 0-7 (top), 8-10 (right), 11-18 (bottom), 19-21 (left)
    movements = []
    new_guard_locations = {}
    
    for current_pos in list(guard_locations.keys()):
        if current_pos != 1:  # Skip the guard that just moved to defend
            guard = guard_locations[current_pos]
            
            # Special handling for guards on the left edge (vertices 19, 20, 21)
            # and transition from vertex 0 to 21
            if current_pos == 0:
                # Top-left corner: should move to vertex 21 (last vertex on left edge)
                new_pos = 21
            elif current_pos == 20:
                # Middle of left edge: should move down to vertex 19
                new_pos = 19
            else:
                # Normal counterclockwise movement
                new_pos = (current_pos - 1) % NUM_VERTICES
            
            new_position = cycle_graph.vertices[new_pos].get_center()
            movements.append(guard.animate.move_to(new_position))
            new_guard_locations[new_pos] = guard
        else:
            # Keep the guard that defended in place at vertex 1
            new_guard_locations[1] = guard_locations[1]
    
    # Animate all guards moving simultaneously
    slide_obj.play(
        *movements,
        attacked_edge.animate.set_color(BLACK).set_stroke(width=3),  # Reset edge color
        run_time=2
    )
    
    # Update guard locations
    guard_locations = new_guard_locations
    
    slide_obj.next_slide()
    
    # Highlight all edges briefly to show they're all covered
    edge_highlights = []
    for edge in cycle_graph.edges.values():
        edge_highlights.append(Flash(edge, color=DEFEND_COLOR, line_length=0.1, num_lines=8))
    
    slide_obj.play(*edge_highlights, run_time=2)
    
    slide_obj.next_slide()
    
    # Fade out all guards
    slide_obj.play(FadeOut(guards), run_time=1)
    
    # Color alternating edges blue and remaining edges pink
    edge_animations = []
    
    # Iterate through all edges in the cycle graph
    for edge_tuple, edge in cycle_graph.edges.items():
        # Determine which vertex is the "starting" vertex for coloring purposes
        v1, v2 = edge_tuple
        
        # For most edges, use the smaller vertex index
        # For the wrap-around edge (0, 21) or (21, 0), use 21 as the starting vertex
        if (v1 == 0 and v2 == NUM_VERTICES - 1) or (v1 == NUM_VERTICES - 1 and v2 == 0):
            start_vertex = NUM_VERTICES - 1  # Edge from vertex 21 to 0
        else:
            start_vertex = min(v1, v2)
        
        # Color based on whether the starting vertex is even or odd
        if start_vertex % 2 == 0:  # Even starting vertex - color blue
            edge_animations.append(edge.animate.set_color(NODE_COLOR).set_stroke(width=5))
        else:  # Odd starting vertex - color pink
            edge_animations.append(edge.animate.set_color(PINK).set_stroke(width=5))
    
    slide_obj.play(*edge_animations, run_time=2)
    
    # Change all vertex colors to black
    vertex_animations = []
    for i in range(NUM_VERTICES):
        vertex = cycle_graph.vertices[i]
        vertex_animations.append(vertex.animate.set_color(BLACK))
    
    slide_obj.play(*vertex_animations, run_time=1)
    
    slide_obj.next_slide()

    # Clear the scene - fade out all objects
    fade_out_animations = []
    fade_out_animations.append(FadeOut(cycle_graph))
    fade_out_animations.append(FadeOut(equation_final))
    fade_out_animations.append(FadeOut(underbrace_right))
    fade_out_animations.append(FadeOut(example_text))
    if 'title' in locals():
        fade_out_animations.append(FadeOut(title))
    
    if fade_out_animations:
        slide_obj.play(*fade_out_animations, run_time=1.5)
        slide_obj.wait(0.5)

def evc_upper_bound_tight(slide_obj):
    
    
    # Continue with the rest of the original function
       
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

    # slide_obj.wait(2)
    
    # Clear the scene
    fade_out_animations = []


    
    # Fade out the graph
    fade_out_animations.append(FadeOut(path_graph))
    
    # Fade out all guards
    fade_out_animations.append(FadeOut(guards))
    
    # Fade out other elements
    fade_out_animations.append(FadeOut(slide5_title))
    fade_out_animations.append(FadeOut(final_attack_indicator))
    fade_out_animations.append(FadeOut(final_attack_text))
    fade_out_animations.append(FadeOut(vulnerable_text))
    fade_out_animations.append(FadeOut(empty_v1))
    fade_out_animations.append(FadeOut(empty_v2))
    
    # Play all fade out animations
    if fade_out_animations:
        slide_obj.play(*fade_out_animations, run_time=1.5)
        slide_obj.wait(0.5)