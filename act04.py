from manim import *
from manim_slides import Slide

# --- Configuration for colors and styles ---
GUARD_COLOR = "#F59E47"      # Orange for stars
NODE_COLOR = "#5899DA"       # Blue for circles
ATTACK_COLOR = "#D76969"     # Red for the attacked edge
DEFEND_COLOR = "#60A472"     # Green for the defended edge
CAPTION_COLOR = WHITE
DEFAULT_FONT_SIZE = 36


def complexity_slide(slide_obj):
    """Display the opening slide with game description"""
    # Title
    main_title = Text("Complexity of EVC", font_size=170, font="Amsterdam", color=BLACK).scale(0.25)
    main_title.to_edge(UP, buff=0.7)
    
    # General Graphs Complexity Section
    general_graphs_header = Text("On General Graphs", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.27)
    general_graphs_header.next_to(main_title, DOWN, buff=0.8)
    
    np_hard_text = Text("NP-hard", font_size=100, font="Heliotrope 3", color="#D76969", slant=ITALIC).scale(0.25)
    conjunction_text = Text(" and ", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    approximation_text = Text("admits a 2-approximation", font_size=100, font="Heliotrope 3", color="#60A472", slant=ITALIC).scale(0.25)
    complexity_description = VGroup(np_hard_text, conjunction_text, approximation_text).arrange(RIGHT, buff=0.1)
    complexity_description.next_to(general_graphs_header, DOWN, buff=0.3)
    
    np_membership_statement = Text("Membership in NP remains open.", font_size=100, font="Heliotrope 3", color="#D76969", slant=ITALIC).scale(0.25)
    np_membership_statement.next_to(general_graphs_header, DOWN, buff=0.3)
    
    # Bipartite Graphs Section
    bipartite_graphs_header = Text("Bipartite Graphs", font_size=100, font="Heliotrope 3", color="#6C5EBD").scale(0.27)
    bipartite_graphs_header.next_to(complexity_description, DOWN, buff=0.8)
    
    bipartite_complexity_text = Text("...also NP-hard, as opposed to Vertex Cover.",
                          font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    bipartite_complexity_text.next_to(bipartite_graphs_header, DOWN, buff=0.3)
    
    # Trees Section
    trees_header = Text("Trees", font_size=100, font="Heliotrope 3", color="#6C5EBD").scale(0.27)
    trees_header.next_to(complexity_description, DOWN, buff=0.8)
    
    trees_formula_text = Text("determined to be one more than the number of internal vertices.",
                          font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    trees_formula_text.next_to(bipartite_graphs_header, DOWN, buff=0.3)
    
    # Vertex Cover Parameterization Section
    vertex_cover_param_header = Text("Parameterized by Vertex Cover", font_size=100, font="Heliotrope 3", color="#60A472").scale(0.27)
    vertex_cover_param_header.next_to(bipartite_complexity_text, DOWN, buff=0.8)
    
    fpt_algorithm_text = Text("a fixed-parameter tractable algorithm is known", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    fpt_algorithm_text.next_to(vertex_cover_param_header, DOWN, buff=0.3)
    kernel_open_problem_text = Text("finding a polynomial kernel is an open problem", font_size=100, font="Heliotrope 3", color="#D76969").scale(0.25)
    kernel_open_problem_text.next_to(fpt_algorithm_text, DOWN, buff=0.3)
    
    # Treewidth Parameterization Section - positioned same as vertex cover param for morphing
    treewidth_param_header = Text("Parameterized by Treewidth", font_size=100, font="Heliotrope 3", color="#D76969").scale(0.27)
    treewidth_param_header.move_to(vertex_cover_param_header.get_center())
    
    para_np_hard_conjecture = Text("conjectured to be para-NP-hard",
                           font_size=100, font="Heliotrope 3", color=BLACK).scale(0.25)
    para_np_hard_conjecture.move_to(fpt_algorithm_text.get_center())
    
    # Animation sequence
    slide_obj.play(FadeIn(main_title))
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    slide_obj.play(
        FadeIn(general_graphs_header),
        FadeIn(complexity_description)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    slide_obj.play(
        ReplacementTransform(complexity_description, np_membership_statement)
    )
    slide_obj.wait(1)
    slide_obj.next_slide()

    slide_obj.play(
        FadeIn(bipartite_graphs_header),
        FadeIn(bipartite_complexity_text)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    slide_obj.play(
        FadeIn(vertex_cover_param_header),
        FadeIn(fpt_algorithm_text)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()

    slide_obj.play(
        FadeIn(kernel_open_problem_text)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    slide_obj.play(
        ReplacementTransform(vertex_cover_param_header, treewidth_param_header),
        ReplacementTransform(fpt_algorithm_text, para_np_hard_conjecture),
        FadeOut(kernel_open_problem_text)
    )
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    slide_obj.play(
        ReplacementTransform(bipartite_graphs_header, trees_header),
        ReplacementTransform(bipartite_complexity_text, trees_formula_text)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    # Fade out everything
    slide_obj.play(
        FadeOut(main_title),
        FadeOut(general_graphs_header),
        FadeOut(complexity_description),
        FadeOut(np_membership_statement),
        FadeOut(bipartite_graphs_header),
        FadeOut(bipartite_complexity_text),
        FadeOut(vertex_cover_param_header) if vertex_cover_param_header in slide_obj.mobjects else FadeOut(treewidth_param_header),
        FadeOut(fpt_algorithm_text) if fpt_algorithm_text in slide_obj.mobjects else FadeOut(para_np_hard_conjecture),
        FadeOut(trees_header),
        FadeOut(trees_formula_text)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()



def np_hard_bipartite_slide(slide_obj):
    """Display the NP-hardness slide for bipartite graphs"""
    # Load and display the bipartite-reduction.png image
    bipartite_image = ImageMobject("bipartite-reduction.png")
    
    # Scale the image to fit the canvas while maintaining aspect ratio
    # Get the current dimensions
    image_width = bipartite_image.width
    image_height = bipartite_image.height
    
    # Calculate scale factors for width and height
    width_scale = config.frame_width / image_width
    height_scale = config.frame_height / image_height
    
    # Use the smaller scale factor to maintain aspect ratio
    scale_factor = min(width_scale, height_scale) * 0.95  # 0.95 for a bit of margin
    
    # Apply the scaling
    bipartite_image.scale(scale_factor)
    
    # Center the image vertically and horizontally
    bipartite_image.move_to(ORIGIN)
    
    # Animation sequence
    slide_obj.play(FadeIn(bipartite_image), run_time=1.5)
    slide_obj.next_slide()
    
    # Keep the image on screen for a moment
    slide_obj.wait(2)
    slide_obj.next_slide()
    
    # Fade out
    slide_obj.play(FadeOut(bipartite_image), run_time=1)
    slide_obj.wait(0.5)


def np_hard_slide(slide_obj):
    """Display the NP-hardness slide"""

    # Configuration
    BLUE_COLOR = "#7DC77A"
    BLACK_COLOR = BLACK
    ORANGE_COLOR = "#F59E47"
    
    # Create blue vertices (8 vertices in a horizontal line)
    num_blue_vertices = 8
    blue_vertices = VGroup()
    blue_positions = []
    
    # Position blue vertices horizontally
    spacing = 1.5
    start_x = -(num_blue_vertices - 1) * spacing / 2
    y_position = -2
    
    for i in range(num_blue_vertices):
        x_pos = start_x + i * spacing
        vertex = Circle(radius=0.2, color=BLUE_COLOR, fill_opacity=1)
        vertex.move_to([x_pos, y_position, 0])
        vertex.set_z_index(2)  # Vertices on top
        blue_vertices.add(vertex)
        blue_positions.append([x_pos, y_position, 0])
    
    # Create black center vertex
    black_vertex = Circle(radius=0.2, color=BLACK_COLOR, fill_opacity=1)
    black_vertex.move_to([0, 0, 0])
    black_vertex.set_z_index(2)  # Vertices on top
    
    # Create orange vertex
    orange_vertex = Circle(radius=0.2, color=ORANGE_COLOR, fill_opacity=1)
    orange_vertex.move_to([0, 2, 0])
    orange_vertex.set_z_index(2)  # Vertices on top
    
    # Create edges from black to all blue vertices
    edges_to_blue = VGroup()
    for pos in blue_positions:
        edge = Line(black_vertex.get_center(), pos, color=BLACK, stroke_width=2)
        edge.set_z_index(1)  # Edges behind vertices
        edges_to_blue.add(edge)
    
    # Create edge from orange to black
    edge_orange_to_black = Line(orange_vertex.get_center(), black_vertex.get_center(),
                                color=BLACK, stroke_width=2)
    edge_orange_to_black.set_z_index(1)  # Edges behind vertices
    
    # Animation sequence
    # 1. Show all blue circles
    slide_obj.play(FadeIn(blue_vertices), run_time=1.5)
    slide_obj.next_slide()
    
    # 2. Show black circle
    slide_obj.play(FadeIn(black_vertex), run_time=1)
    slide_obj.next_slide()
    
    # 3. Show all lines from black to blue (they will appear behind the vertices)
    slide_obj.play(Create(edges_to_blue, lag_ratio=0.05), run_time=2)
    slide_obj.next_slide()
    
    # 4. Show orange vertex along with line to black vertex
    slide_obj.play(
        FadeIn(orange_vertex),
        Create(edge_orange_to_black),
        run_time=1.5
    )
    slide_obj.next_slide()
    
    # Add guard icons
    guards_on_center = Group()  # Use Group for ImageMobjects
    
    # Add security.png to orange and black vertices
    security_orange = ImageMobject("security.png").scale(0.2)
    security_orange.move_to(orange_vertex.get_center())
    security_orange.set_z_index(3)  # Above vertices
    guards_on_center.add(security_orange)
    
    security_black = ImageMobject("security.png").scale(0.2)
    security_black.move_to(black_vertex.get_center())
    security_black.set_z_index(3)  # Above vertices
    guards_on_center.add(security_black)
    
    # Add guard.png to 2nd, 4th, 5th, and 7th blue vertices (0-indexed: 1, 3, 4, 6)
    guards_on_blue = Group()  # Use Group for ImageMobjects
    guard_positions = [1, 3, 4, 6]  # 0-indexed positions
    
    for idx in guard_positions:
        guard = ImageMobject("guard.png").scale(0.2)
        guard.move_to(blue_vertices[idx].get_center())
        guard.set_z_index(3)  # Above vertices
        guards_on_blue.add(guard)
    
    # Animate guards appearing
    slide_obj.play(
        FadeIn(guards_on_center),
        FadeIn(guards_on_blue),
        run_time=1.5
    )
    slide_obj.next_slide()
    
   
    # Add edge between 7th and 8th blue vertices (indices 6 and 7)
    edge_7_8 = Line(blue_vertices[6].get_center(), blue_vertices[7].get_center(),
                    color=BLACK, stroke_width=2)
    edge_7_8.set_z_index(1)  # Behind vertices
    
    slide_obj.play(Create(edge_7_8), run_time=1)
    slide_obj.next_slide()
    
    # Attack the edge between 7th and 8th vertices
    slide_obj.play(
        edge_7_8.animate.set_color(ATTACK_COLOR).set_stroke(width=5),
        run_time=1
    )
    slide_obj.next_slide()
    
    # Move guard from 7th to 8th blue vertex
    # Find which guard is on vertex 6 (7th vertex, 0-indexed)
    guard_on_7th = None
    for i, idx in enumerate(guard_positions):
        if idx == 6:
            guard_on_7th = guards_on_blue[i]
            break
    
    if guard_on_7th:
        slide_obj.play(
            guard_on_7th.animate.move_to(blue_vertices[7].get_center()),
            edge_7_8.animate.set_color(DEFEND_COLOR),
            run_time=1.5
        )
    slide_obj.next_slide()
    
    # Move guard from black circle to 7th blue circle
    slide_obj.play(
        security_black.animate.move_to(blue_vertices[6].get_center()),
        run_time=1.5
    )
    slide_obj.next_slide()
    
    # Move guard from orange circle to black circle
    slide_obj.play(
        security_orange.animate.move_to(black_vertex.get_center()),
        run_time=1.5
    )
    slide_obj.next_slide()
    
    # Reset edge color
    slide_obj.play(
        edge_7_8.animate.set_color(BLACK).set_stroke(width=2),
        run_time=0.5
    )
    slide_obj.next_slide()
    
    # Add edge between 1st and 2nd blue vertices (indices 0 and 1)
    edge_1_2 = Line(blue_vertices[0].get_center(), blue_vertices[1].get_center(),
                    color=BLACK, stroke_width=2)
    edge_1_2.set_z_index(1)  # Behind vertices
    
    slide_obj.play(Create(edge_1_2), run_time=1)
    slide_obj.next_slide()
    
    # Attack the edge between 1st and 2nd vertices
    slide_obj.play(
        edge_1_2.animate.set_color(ATTACK_COLOR).set_stroke(width=5),
        run_time=1
    )
    slide_obj.next_slide()
    
    # Move guard from 2nd to 1st blue vertex
    # Find which guard is on vertex 1 (2nd vertex, 0-indexed)
    guard_on_2nd = None
    for i, idx in enumerate(guard_positions):
        if idx == 1:
            guard_on_2nd = guards_on_blue[i]
            break
    
    if guard_on_2nd:
        slide_obj.play(
            guard_on_2nd.animate.move_to(blue_vertices[0].get_center()),
            edge_1_2.animate.set_color(DEFEND_COLOR),
            run_time=1.5
        )
    slide_obj.next_slide()
    
    # Move guard from black circle (which is security_orange now) to 2nd blue circle
    slide_obj.play(
        security_orange.animate.move_to(blue_vertices[1].get_center()),
        run_time=1.5
    )
    slide_obj.next_slide()
    
    # Move guard from 7th blue vertex (which is security_black now) back to black vertex
    slide_obj.play(
        security_black.animate.move_to(black_vertex.get_center()),
        run_time=1.5
    )
    slide_obj.next_slide()
    
    # Reset edge color
    slide_obj.play(
        edge_1_2.animate.set_color(BLACK).set_stroke(width=2),
        run_time=0.5
    )
    
    # Move guard from 8th (last) blue vertex back to 7th blue vertex
    # The guard_on_7th moved to vertex 7 (8th vertex) earlier
    if guard_on_7th:
        slide_obj.play(
            guard_on_7th.animate.move_to(blue_vertices[6].get_center()),
            run_time=1.5
        )
    slide_obj.next_slide()
    
    # Clear the scene - fade out all objects
    fade_out_animations = []
    fade_out_animations.append(FadeOut(blue_vertices))
    fade_out_animations.append(FadeOut(black_vertex))
    fade_out_animations.append(FadeOut(orange_vertex))
    fade_out_animations.append(FadeOut(edges_to_blue))
    fade_out_animations.append(FadeOut(edge_orange_to_black))
    fade_out_animations.append(FadeOut(edge_7_8))
    fade_out_animations.append(FadeOut(edge_1_2))
    fade_out_animations.append(FadeOut(guards_on_center))
    fade_out_animations.append(FadeOut(guards_on_blue))
    
    if fade_out_animations:
        slide_obj.play(*fade_out_animations, run_time=1.5)
        slide_obj.wait(0.5)
    
    # Return all created objects for potential further manipulation
    # Note: We return a Group containing all elements since we have mixed types
    all_objects = Group(blue_vertices, black_vertex, orange_vertex,
                       edges_to_blue, edge_orange_to_black, edge_7_8, edge_1_2, guards_on_center, guards_on_blue)
    return all_objects
