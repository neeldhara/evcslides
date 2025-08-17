from manim import *
from manim_slides import Slide
import numpy as np

class GraphDefenseAnimation(Slide):
    def construct(self):
        # Set white background
        self.camera.background_color = WHITE
        
        # Define graph structure - two connected components
        # Left component (square with diagonals)
        left_positions = {
            0: np.array([-6, 1, 0]),    # top-left
            1: np.array([-4, 1, 0]),    # top-right
            2: np.array([-6, -1, 0]),   # bottom-left
            3: np.array([-4, -1, 0]),   # bottom-right
        }
        
        # Right component (path graph)
        right_positions = {
            4: np.array([-2, 0, 0]),
            5: np.array([-0.5, 0, 0]),
            6: np.array([1, 0, 0]),
            7: np.array([2.5, 0, 0]),
            8: np.array([4, 0, 0]),
        }
        
        # Combine all positions
        all_positions = {**left_positions, **right_positions}
        
        # Define edges
        edges = [
            (0, 1), (0, 2), (0, 3),  # Left component edges
            (1, 2), (1, 3),
            (2, 3),
            (4, 5), (5, 6), (6, 7), (7, 8),  # Right component edges
        ]
        
        # Create graph
        vertices = {}
        edge_objects = {}
        
        # Create vertices
        for v, pos in all_positions.items():
            vertices[v] = Circle(radius=0.2, color=BLACK, fill_opacity=0).move_to(pos)
        
        # Create edges
        for i, (u, v) in enumerate(edges):
            edge_objects[i] = Line(
                all_positions[u], 
                all_positions[v], 
                color=BLACK,
                stroke_width=2
            )
        
        # Add graph to scene
        graph = VGroup(*edge_objects.values(), *vertices.values())
        
        # Step (a): Initial positions with guards (star-shaped vertices)
        guards_initial = [0, 1, 2, 5, 7]  # Initial guard positions
        guard_stars = {}
        
        for g in guards_initial:
            star = Star(
                n=5,
                outer_radius=0.25,
                inner_radius=0.15,
                color=ORANGE,
                fill_opacity=1
            ).move_to(all_positions[g])
            guard_stars[g] = star
        
        # Non-guard vertices (circles)
        non_guards_initial = [v for v in all_positions.keys() if v not in guards_initial]
        circles = {}
        for v in non_guards_initial:
            circle = Circle(
                radius=0.2,
                color=BLUE,
                fill_opacity=1,
                stroke_color=BLUE
            ).move_to(all_positions[v])
            circles[v] = circle
        
        # Title for step (a)
        # Show initial configuration
        self.play(
            *[Create(edge) for edge in edge_objects.values()],
            *[FadeIn(star) for star in guard_stars.values()],
            *[FadeIn(circle) for circle in circles.values()],
            run_time=1.5
        )
        self.wait(1)
        self.next_slide()

        # Attack on edge (7,8)
        attacked_edge_7_8 = edge_objects[8] # Edge (7,8) is the 9th edge, index 8
        self.play(attacked_edge_7_8.animate.set_color(RED))
        self.wait(1)
        self.next_slide()

        # Guard at 7 moves to 8
        guard_to_move = guard_stars[7]
        target_pos = all_positions[8]
        
        self.play(
            MoveAlongPath(guard_to_move, Line(all_positions[7], target_pos)),
            attacked_edge_7_8.animate.set_color(GREEN),
            run_time=1.5
        )
        # guard_stars.pop(7)
        guard_stars[8] = guard_to_move
        self.remove(circles[8])
        self.wait(1)
        self.next_slide()

        # Vulnerable edge (6,7) becomes red
        self.play(attacked_edge_7_8.animate.set_color(BLACK))
        vulnerable_edge_6_7 = edge_objects[7] # Edge (6,7) is the 8th edge
        self.play(vulnerable_edge_6_7.animate.set_color(RED))
        self.wait(1)
        self.next_slide()

        # Guard at 5 moves to 6
        guard_to_move_2 = guard_stars[5]
        target_pos_2 = all_positions[6]
        
        self.play(
            MoveAlongPath(guard_to_move_2, Line(all_positions[5], target_pos_2)),
            vulnerable_edge_6_7.animate.set_color(GREEN),
            run_time=1.5
        )
        guard_stars.pop(5)
        guard_stars[6] = guard_to_move_2
        # self.remove(circles[6])
        self.add(Circle(radius=0.2, color=BLUE, fill_opacity=1, stroke_color=BLUE).move_to(all_positions[5]))
        self.wait(1)
        self.next_slide()

        # All edges back to black
        self.play(
            *[edge.animate.set_color(BLACK) for edge in edge_objects.values()],
            run_time=1
        )
        self.wait(2)
        self.next_slide()