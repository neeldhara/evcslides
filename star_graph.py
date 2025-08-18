from manim import *
from manim_slides import Slide

def create_star_graph(slide_obj):
    """Create a star graph visualization with blue vertices, black center, and orange vertex"""
    
    # Configuration
    BLUE_COLOR = "#5899DA"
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
        blue_vertices.add(vertex)
        blue_positions.append([x_pos, y_position, 0])
    
    # Create black center vertex
    black_vertex = Circle(radius=0.2, color=BLACK_COLOR, fill_opacity=1)
    black_vertex.move_to([0, 0, 0])
    
    # Create orange vertex
    orange_vertex = Circle(radius=0.2, color=ORANGE_COLOR, fill_opacity=1)
    orange_vertex.move_to([0, 2, 0])
    
    # Create edges from black to all blue vertices
    edges_to_blue = VGroup()
    for pos in blue_positions:
        edge = Line(black_vertex.get_center(), pos, color=BLACK, stroke_width=2)
        edges_to_blue.add(edge)
    
    # Create edge from orange to black
    edge_orange_to_black = Line(orange_vertex.get_center(), black_vertex.get_center(), 
                                color=BLACK, stroke_width=2)
    
    # Animation sequence
    # 1. Show all blue circles
    slide_obj.play(FadeIn(blue_vertices, lag_ratio=0.1), run_time=1.5)
    slide_obj.next_slide()
    
    # 2. Show black circle
    slide_obj.play(FadeIn(black_vertex), run_time=1)
    slide_obj.next_slide()
    
    # 3. Show all lines from black to blue
    slide_obj.play(Create(edges_to_blue, lag_ratio=0.05), run_time=2)
    slide_obj.next_slide()
    
    # 4. Show orange vertex along with line to black vertex
    slide_obj.play(
        FadeIn(orange_vertex),
        Create(edge_orange_to_black),
        run_time=1.5
    )
    slide_obj.next_slide()
    
    return VGroup(blue_vertices, black_vertex, orange_vertex, edges_to_blue, edge_orange_to_black)

# Test class
class StarGraphDemo(Slide):
    def construct(self):
        self.camera.background_color = WHITE
        star_graph = create_star_graph(self)
        self.wait(2)

if __name__ == "__main__":
    # Run with: manim -pql star_graph.py StarGraphDemo
    pass