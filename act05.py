from manim import *
from manim_slides import Slide

# --- Configuration for colors and styles ---
GUARD_COLOR = "#F59E47"      # Orange for stars
NODE_COLOR = "#5899DA"       # Blue for circles
ATTACK_COLOR = "#D76969"     # Red for the attacked edge
DEFEND_COLOR = "#60A472"     # Green for the defended edge
CAPTION_COLOR = BLACK
DEFAULT_FONT_SIZE = 36


def cycles_elementary(slide_obj):
       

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
    
    # Set z-index to ensure vertices appear on top of edges
    for vertex in cycle_graph.vertices.values():
        vertex.set_z_index(2)
    for edge in cycle_graph.edges.values():
        edge.set_z_index(1)
    
    # Display the cycle
    slide_obj.play(Create(cycle_graph))
    slide_obj.next_slide()
    
    # Keep all edges black, alternate vertices between green and orange
    vertex_animations = []
    
    # Define colors for alternating vertices
    GREEN_COLOR = "#60A472"  # Green color
    ORANGE_COLOR = "#F59E47"  # Orange color
    
    # Color vertices alternating between green and orange
    for i in range(NUM_VERTICES):
        vertex = cycle_graph.vertices[i]
        if i % 2 == 0:  # Even index - color green
            vertex_animations.append(vertex.animate.set_color(GREEN_COLOR))
        else:  # Odd index - color orange
            vertex_animations.append(vertex.animate.set_color(ORANGE_COLOR))
    
    # Apply vertex color changes
    slide_obj.play(*vertex_animations, run_time=2)
    slide_obj.next_slide()
    
    # Add a line connecting an orange vertex and a green vertex
    # Let's connect vertex 5 (odd - orange) and vertex 10 (even - green)
    orange_vertex = 5  # Odd index - orange
    green_vertex = 10  # Even index - green
    
    # Create a dashed line between the orange and green vertices
    new_edge = DashedLine(
        cycle_graph.vertices[orange_vertex].get_center(),
        cycle_graph.vertices[green_vertex].get_center(),
        color="#D76969",  # Pink/red color to match the highlighted edges
        stroke_width=4,
        dash_length=0.1,
        dashed_ratio=0.5
    )
    new_edge.set_z_index(1)  # Ensure edge is behind vertices
    
    # Animate the creation of this new edge
    slide_obj.play(Create(new_edge), run_time=1.5)
    slide_obj.next_slide()
    
    # Make alternate edges in the cycle dashed (every other edge)
    edge_updates = []
    dashed_edges = []
    
    # Create a list of edges in order around the cycle
    edge_list = []
    for i in range(NUM_VERTICES):
        next_i = (i + 1) % NUM_VERTICES
        # Find the edge between vertex i and next_i
        if (i, next_i) in cycle_graph.edges:
            edge_list.append(((i, next_i), cycle_graph.edges[(i, next_i)]))
        elif (next_i, i) in cycle_graph.edges:
            edge_list.append(((next_i, i), cycle_graph.edges[(next_i, i)]))
    
    # Make every other edge dashed (odd-indexed edges in the list)
    for idx, (edge_tuple, edge) in enumerate(edge_list):
        if idx == 5 or idx == 9 or idx == 7:
            continue
        if idx % 2 == 1 or idx == 6 or idx == 8:  # Make odd-indexed edges dashed
            v1, v2 = edge_tuple
            # Replace with dashed edge
            dashed_edge = DashedLine(
                cycle_graph.vertices[v1].get_center(),
                cycle_graph.vertices[v2].get_center(),
                color="#D76969",  # Pink/red color
                stroke_width=4,
                dash_length=0.1,
                dashed_ratio=0.5
            )
            dashed_edge.set_z_index(1)  # Ensure dashed edge is behind vertices
            edge_updates.append(FadeOut(edge))
            edge_updates.append(FadeIn(dashed_edge))
            dashed_edges.append(dashed_edge)
    
    # Apply all edge updates
    slide_obj.play(*edge_updates, run_time=2)
    slide_obj.next_slide()
    
    # Make all edges black again
    edge_reset_animations = []
    
    # Reset the diagonal edge to black
    black_diagonal_edge = Line(
        cycle_graph.vertices[orange_vertex].get_center(),
        cycle_graph.vertices[green_vertex].get_center(),
        color=BLACK,
        stroke_width=3
    )
    black_diagonal_edge.set_z_index(1)
    edge_reset_animations.append(FadeOut(new_edge))
    edge_reset_animations.append(FadeIn(black_diagonal_edge))
    
    # Reset all dashed edges back to solid black
    for dashed_edge in dashed_edges:
        edge_reset_animations.append(FadeOut(dashed_edge))
    
    # Recreate all edges as solid black
    for edge_tuple, edge in cycle_graph.edges.items():
        if edge not in slide_obj.mobjects:  # Only recreate edges that were replaced
            v1, v2 = edge_tuple
            black_edge = Line(
                cycle_graph.vertices[v1].get_center(),
                cycle_graph.vertices[v2].get_center(),
                color=BLACK,
                stroke_width=3
            )
            black_edge.set_z_index(1)
            edge_reset_animations.append(FadeIn(black_edge))
    
    # Apply all edge reset animations
    slide_obj.play(*edge_reset_animations, run_time=2)
    
    # Ensure all vertices are on top of the edges
    for vertex in cycle_graph.vertices.values():
        vertex.set_z_index(3)  # Set higher z-index to ensure vertices are on top
    
    slide_obj.next_slide()
    
    # Add light grey lines connecting every orange-green pair
    grey_lines = []
    LIGHT_GREY = "#3AB680"
    
    # Create lines between all orange (odd) and green (even) vertex pairs
    for i in range(NUM_VERTICES):
        if i % 2 == 0:  # Green vertex (even)
            for j in range(NUM_VERTICES):
                if j % 2 == 1:  # Orange vertex (odd)
                    # Create a light grey line between green and orange vertices
                    grey_line = Line(
                        cycle_graph.vertices[i].get_center(),
                        cycle_graph.vertices[j].get_center(),
                        color=LIGHT_GREY,
                        stroke_width=1,
                        stroke_opacity=0.75
                    )
                    grey_line.set_z_index(0)  # Put grey lines behind everything
                    grey_lines.append(grey_line)
    
    # Fade in grey lines one by one
    for grey_line in grey_lines:
        slide_obj.play(FadeIn(grey_line), run_time=0.1)
    
    slide_obj.next_slide()
    
    
    # Add vertex labels for debugging
    vertex_labels = VGroup()
    for i in range(NUM_VERTICES):
        vertex = cycle_graph.vertices[i]
        label = Text(str(i), font_size=20, color=RED)
        # Position label slightly outside the vertex
        label.next_to(vertex, UP*0.3)
        vertex_labels.add(label)
    
    # slide_obj.play(FadeIn(vertex_labels), run_time=1)
    slide_obj.next_slide()
    
    # Clear the scene - fade out all objects
    fade_out_animations = []
    
    # Fade out the cycle graph and its vertices
    fade_out_animations.append(FadeOut(cycle_graph))
    
    # Fade out all grey lines
    for grey_line in grey_lines:
        fade_out_animations.append(FadeOut(grey_line))
    
    # Fade out the black diagonal edge if it exists
    if 'black_diagonal_edge' in locals():
        fade_out_animations.append(FadeOut(black_diagonal_edge))
    
    # Fade out any remaining black edges that were recreated
    if 'edge_reset_animations' in locals():
        # Find all the black edges that were created during reset
        for anim in edge_reset_animations:
            if isinstance(anim, FadeIn):
                fade_out_animations.append(FadeOut(anim.mobject))
    
    # Fade out vertex labels if they exist
    if 'vertex_labels' in locals():
        fade_out_animations.append(FadeOut(vertex_labels))
    
    # Play all fade out animations
    if fade_out_animations:
        slide_obj.play(*fade_out_animations, run_time=1.5)
        slide_obj.wait(0.5)


def elementary(slide_obj):
    """Display the definition and theorem about elementary bipartite graphs"""
    
    # Scene 1: Definition
    # Create the definition title
    definition_title = Text("Elementary Bipartite Graphs", font_size=100, font="Amsterdam", color=BLACK, weight=BOLD).scale(0.5)
    definition_title.move_to(UP * 3)
    
    # First paragraph - definition of allowed/forbidden lines
    paragraph1 = VGroup(
        Text("An edge of graph G (bipartite or not) is said to be", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.22),
        Text("allowed if it lies in some perfect matching of G", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.22),
        Text("and is forbidden otherwise.", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.22),
    )
    paragraph1.arrange(DOWN, center=True, buff=0.2)
    paragraph1.next_to(definition_title, DOWN, buff=0.8)
    
    # Second paragraph - definition of elementary
    paragraph2 = VGroup(
        Text("A graph G is said to be elementary if its allowed edges form a", font_size=100, font="Heliotrope 3", color=BLACK, weight=BOLD).scale(0.22),
        Text("connected subgraph of G.", font_size=100, font="Heliotrope 3", color=BLACK, weight=BOLD).scale(0.22),
    )
    paragraph2.arrange(DOWN, center=True, buff=0.2)
    paragraph2.next_to(paragraph1, DOWN, buff=0.6)
    
    # Third paragraph - historical context
    paragraph3 = VGroup(
        Text("The term \"elementary\" for this concept was coined by Hetyei in the", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.22),
        Text("1960's, although the idea itself is much older. Indeed we can find", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.22),
        Text("this idea employed by König in his 1915 paper!", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.22),
    )
    paragraph3.arrange(DOWN, center=True, buff=0.2)
    paragraph3.next_to(paragraph2, DOWN, buff=0.6)
    
    # Fourth paragraph - bipartite case
    paragraph4 = VGroup(
        Text("In the case of bipartite graphs there are several useful alternate", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.22),
        Text("definitions of this notion.", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.22),
    )
    paragraph4.arrange(DOWN, center=True, buff=0.2)
    paragraph4.next_to(paragraph2, DOWN, buff=0.6)
    
    # Animate the definition
    slide_obj.play(FadeIn(definition_title))
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    # Animate first paragraph
    for line in paragraph1:
        slide_obj.play(Write(line, shift=DOWN*0.2), run_time=0.6)
    
    slide_obj.next_slide()
    
    # Animate second paragraph (main definition)
    for line in paragraph2:
        slide_obj.play(Write(line, shift=DOWN*0.2), run_time=0.6)
    
    slide_obj.next_slide()
    
    # Animate fourth paragraph
    for line in paragraph4:
        slide_obj.play(Write(line, shift=DOWN*0.2), run_time=0.6)
    
    slide_obj.next_slide()
    
    # Fade out definition
    slide_obj.play(
        FadeOut(definition_title),
        FadeOut(paragraph1),
        FadeOut(paragraph2),
        FadeOut(paragraph4),
        run_time=1
    )
    slide_obj.wait(0.5)
    
    # Scene 2: Theorem
    theorem_title = Text("THEOREM 4.1.1", font_size=100, font="Heliotrope 3", color=BLACK, weight=BOLD).scale(0.25)
    theorem_title.to_edge(UP, buff=0.5)
    
    # Create theorem intro with math
    theorem_intro = VGroup(
        Text("Suppose G is a bipartite graph with bipartition ", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25),
        Tex("$(U,W)$", color=BLACK).scale(0.8),
        Text(".", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    ).arrange(RIGHT, buff=0.1)
    theorem_intro.next_to(theorem_title, DOWN, buff=0.4)
    
    theorem_subtitle = Text(
        "Then the following are equivalent:",
        font_size=100, font="Heliotrope 3", color=BLACK, slant=ITALIC
    ).scale(0.25)
    theorem_subtitle.next_to(theorem_intro, DOWN, buff=0.3)
    
    # Create bullet points for the theorem with proper TeX formatting
    bullet_point_1 = VGroup(
        Text("(i)   G is elementary;", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    )
    
    bullet_point_2 = VGroup(
        Text("(ii)  G has exactly two minimum vertex covers, namely U and W;", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    )
    
    # Point (iii) with proper math formatting
    bullet_point_3_line1 = VGroup(
        Text("(iii) ", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25),
        Tex("$|U| = |W|$", color=BLACK).scale(0.8),
        Text(" and for every non-empty proper subset X of U,", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    ).arrange(RIGHT, buff=0.1)
    
    bullet_point_3_line2 = VGroup(
        Text("      ", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25),
        Tex("$|\\Gamma(X)| \\geq |X| + 1$", color=BLACK).scale(0.8),
        Text(";", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    ).arrange(RIGHT, buff=0.1)
    
    bullet_point_3 = VGroup(bullet_point_3_line1, bullet_point_3_line2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
    
    # Point (iv) with proper math formatting
    bullet_point_4_line1 = VGroup(
        Text("(iv) ", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25),
        Tex("$G = K_2$", color=BLACK).scale(0.8),
        Text(", or ", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25),
        Tex("$|V(G)| \\geq 4$", color=BLACK).scale(0.8),
        Text(" and for any ", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25),
        Tex("$u \\in U, w \\in W$", color=BLACK).scale(0.8),
        Text(",", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    ).arrange(RIGHT, buff=0.1)
    
    bullet_point_4_line2 = VGroup(
        Text("      ", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25),
        Tex("$G - u - w$", color=BLACK).scale(0.8),
        Text(" has a perfect matching;", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    ).arrange(RIGHT, buff=0.1)
    
    bullet_point_4 = VGroup(bullet_point_4_line1, bullet_point_4_line2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
    
    bullet_point_5 = VGroup(
        Text("(v)  G is connected and every edge of G is allowed.", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    )
    
    
    bullet_point_5_red = VGroup(
        Text("(v)  G is connected and every edge of G is allowed.", font_size=100, font="Heliotrope 3", color="#239C8C").scale(0.25)
    )
    
    # Arrange all bullet points
    bullet_points = VGroup(
        bullet_point_1,
        bullet_point_2,
        bullet_point_3,
        bullet_point_4,
        bullet_point_5
    )


    # Arrange all bullet points
    bullet_points2 = VGroup(
        bullet_point_1,
        bullet_point_2,
        bullet_point_3,
        bullet_point_4,
        bullet_point_5_red
    )

    bullet_points.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
    bullet_points.next_to(theorem_subtitle, DOWN, buff=0.5)
    

    bullet_points2.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
    bullet_points2.next_to(theorem_subtitle, DOWN, buff=0.5)
    
    # Animate the theorem
    slide_obj.play(Write(theorem_title))
    slide_obj.wait(0.5)
    
    slide_obj.play(FadeIn(theorem_intro, shift=DOWN*0.2))
    slide_obj.wait(0.5)
    
    slide_obj.play(FadeIn(theorem_subtitle, shift=DOWN*0.2))
    slide_obj.next_slide()
    
    # Animate each bullet point one by one
    for point in bullet_points:
        if isinstance(point, VGroup) and len(point) > 1:  # For multi-line points
            for subpoint in point:
                slide_obj.play(FadeIn(subpoint, shift=RIGHT*0.3), run_time=0.8)
        else:
            slide_obj.play(FadeIn(point, shift=RIGHT*0.3), run_time=0.8)
        slide_obj.next_slide()
    
    # Keep everything on screen for a moment
    slide_obj.wait(1)
    slide_obj.play(ReplacementTransform(bullet_points,bullet_points2))
    
    slide_obj.next_slide()                
    slide_obj.play(
        FadeOut(theorem_intro),
        FadeOut(theorem_subtitle),
        FadeOut(bullet_points2),
        FadeOut(theorem_title),
        run_time=1.5
    )
    slide_obj.wait(0.5)

def easy_forward_direction(slide_obj):
    """Display the easy forward direction of the theorem"""
    
    # Create a bipartite graph matching (5 nodes on each side)
    left_nodes = [0, 1, 2, 3, 4]
    right_nodes = [5, 6, 7, 8, 9]
    
    # Initial matching edges (horizontal connections)
    matching_edges = [(0, 5), (1, 6), (2, 7), (3, 8), (4, 9)]
    
    # Create layout for bipartite graph
    layout_dict = {}
    
    # Position left nodes
    for i, node in enumerate(left_nodes):
        layout_dict[node] = [-3, 2 - i * 1, 0]
    
    # Position right nodes
    for i, node in enumerate(right_nodes):
        layout_dict[node] = [3, 2 - i * 1, 0]
    
    # Create the initial matching graph
    matching_graph = Graph(
        left_nodes + right_nodes,
        matching_edges,
        layout=layout_dict,
        vertex_config={"color": NODE_COLOR, "radius": 0.25},
        edge_config={"color": BLACK, "stroke_width": 3},
    )
    
    # Set z-indices
    for vertex in matching_graph.vertices.values():
        vertex.set_z_index(2)
    for edge in matching_graph.edges.values():
        edge.set_z_index(1)
    
    # Display the initial matching
    slide_obj.play(FadeIn(matching_graph))
    slide_obj.next_slide()
    
    # Create guards (using ImageMobject for security.png) on left column nodes
    guards = Group()  # Use Group instead of VGroup for ImageMobjects
    for node in left_nodes:
        guard = ImageMobject("security.png")
        guard.scale(0.2)  # Scale to fit on the nodes
        guard.move_to(matching_graph.vertices[node].get_center())
        guard.set_z_index(3)  # Above vertices
        guards.add(guard)
    
    # Add guards to the left column
    slide_obj.play(*[FadeIn(guard) for guard in guards])
    slide_obj.next_slide()
    
    # Create the orange diagonal edge (from node 3 to node 6)
    orange_edge = Line(
        matching_graph.vertices[3].get_center(),
        matching_graph.vertices[6].get_center(),
        color=GUARD_COLOR,  # Orange color
        stroke_width=4
    )
    orange_edge.set_z_index(1)
    
    # Fade in the orange edge
    slide_obj.play(FadeIn(orange_edge))
    slide_obj.next_slide()
    
    # Create the green edges (additional connections)
    green_edges = VGroup()
    
    # Add green edges based on the right panel pattern
    green_connections = [
        (0, 8),  # Top node to second right
        (1, 5),  # Second left to top right
        (2, 7),  # Middle left to fourth right
        (4, 9),  # Bottom left to middle right
    ]
    
    for start, end in green_connections:
        green_edge = Line(
            matching_graph.vertices[start].get_center(),
            matching_graph.vertices[end].get_center(),
            color=DEFEND_COLOR,  # Green color
            stroke_width=4
        )
        green_edge.set_z_index(1)
        green_edges.add(green_edge)
    
    # Fade in all green edges
    slide_obj.play(*[FadeIn(edge) for edge in green_edges])
    slide_obj.next_slide()
    
    # Move guards along the edges to the right side
    # Each guard will follow its path to the right column
    move_animations = []
    
    # Define paths for each guard
    guard_paths = [
        (guards[0], matching_graph.vertices[8]),  # Guard 0 -> node 6 (via green edge)
        (guards[1], matching_graph.vertices[5]),  # Guard 1 -> node 5 (via green edge)
        (guards[2], matching_graph.vertices[7]),  # Guard 2 -> node 8 (via green edge)
        (guards[3], matching_graph.vertices[6]),  # Guard 3 -> node 6 (via orange edge)
        (guards[4], matching_graph.vertices[9]),  # Guard 4 -> node 7 (via green edge)
    ]
    
    # Create movement animations
    for guard, target_vertex in guard_paths:
        move_animations.append(
            guard.animate.move_to(target_vertex.get_center())
        )
    
    # Animate all guards moving simultaneously
    slide_obj.play(*move_animations, run_time=3)
    slide_obj.next_slide()
    
    # Keep everything on screen for a moment
    slide_obj.wait(1)
    
    # Fade out everything
    slide_obj.play(
        FadeOut(matching_graph),
        FadeOut(guards),
        FadeOut(orange_edge),
        FadeOut(green_edges),
        run_time=1.5
    )
    slide_obj.wait(0.5)
    
    # Create the Elementary -> Spartan scene
    # Create "Elementary" text (green)
    elementary_text = Text(
        "Elementary",
        font="Heliotrope 3",
        font_size=100,
        color=DEFEND_COLOR  # Green color
    ).scale(0.42)
    elementary_text.move_to(UP * 2)
    
    # Create "Spartan" text (red)
    spartan_text = Text(
        "Spartan",
        font="Heliotrope 3",
        font_size=100,
        color=ATTACK_COLOR  # Red color
    ).scale(0.42)
    spartan_text.move_to(DOWN * 2)
    
    # Create arrow pointing from Elementary to Spartan
    arrow = Arrow(
        start=elementary_text.get_bottom() + DOWN * 0.3,
        end=spartan_text.get_top() + UP * 0.3,
        color=BLACK,
        stroke_width=4,
        buff=0
    )
    
    # Animate the scene
    slide_obj.play(FadeIn(elementary_text))
    slide_obj.wait(0.5)
    slide_obj.play(GrowArrow(arrow))
    slide_obj.wait(0.5)
    slide_obj.play(FadeIn(spartan_text))
    slide_obj.next_slide()
    
    # Rotate the arrow 180 degrees to point upwards
    slide_obj.play(Rotate(arrow, angle=PI, about_point=arrow.get_center()))
    slide_obj.next_slide()
    
    # Add text at the bottom
    bottom_text_1 = Text(
        "Indeed, holds for bipartite graphs!",
        font="Heliotrope 3",
        font_size=100,
        color=BLACK
    ).scale(0.25)
    bottom_text_1.to_edge(DOWN, buff=0.5)
    
    slide_obj.play(FadeIn(bottom_text_1))
    slide_obj.next_slide()
    
    # Replace with new text
    bottom_text_2 = Text(
        "Even for König graphs.",
        font="Heliotrope 3",
        font_size=100,
        color=BLACK
    ).scale(0.25)
    bottom_text_2.to_edge(DOWN, buff=0.5)
    
    slide_obj.play(ReplacementTransform(bottom_text_1, bottom_text_2))
    slide_obj.next_slide()
    
    # Keep on screen
    slide_obj.wait(1)
    
    # Clear the scene - fade out all objects
    fade_out_animations = []
    fade_out_animations.append(FadeOut(elementary_text))
    fade_out_animations.append(FadeOut(spartan_text))
    fade_out_animations.append(FadeOut(arrow))
    fade_out_animations.append(FadeOut(bottom_text_2))
    
    if fade_out_animations:
        slide_obj.play(*fade_out_animations, run_time=1.5)
        slide_obj.wait(0.5)