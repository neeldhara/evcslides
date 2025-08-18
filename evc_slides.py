from manim import *
from manim_slides import Slide
from manim.utils.space_ops import rotate_vector

# Import slide functions from external file
from act01 import (
    intro_slide,
    opening_slide,
    show_initial_graph,
    perform_first_attack,
    conclude_attack,
    perform_second_attack,
    GUARD_COLOR,
    NODE_COLOR,
    ATTACK_COLOR,
    DEFEND_COLOR,
    CAPTION_COLOR,
    DEFAULT_FONT_SIZE
)

from act02 import evc_inequality
from act03 import evc_upper_bound_tight, evc_lower_bound_tight
from act04 import complexity_slide, np_hard_slide

from act08 import (
    animate_grid_proof,
    get_square_grid, get_square_guard_coords, get_square_neighbors, get_square_move_direction,
    get_octagonal_grid, get_octagonal_guard_coords, get_octagonal_neighbors,
    get_hexagonal_grid, get_hexagonal_guard_coords, get_hexagonal_neighbors, get_hexagonal_move_direction,
    get_triangular_grid, get_triangular_guard_coords, get_triangular_neighbors
)

# Configure to remove black bars and use white background
config.background_color = WHITE

class Current(Slide):
    def construct(self):
        # Uncomment to use intro slide
        # intro_slide(self)
        
        # PART I. 
        # Introduction to the setup with an example.
        # TODO: add something about the death spiral number.

        # Display opening slide
        # opening_slide(self)
        
        # Graph setup
        eg1_nodes_layout = {
            'A1': [-6, 1, 0], 'A2': [-4, 1, 0], 'A3': [-2, 1, 0],
            'A4': [0, 1, 0], 'A5': [2, 1, 0], 'A6': [4, 1, 0],
            'B1': [-6, -1, 0], 'B2': [-4, -1, 0], 'B3': [-2, -1, 0],
            'B4': [0, -1, 0], 'B5': [2, -1, 0], 'B7': [6, -1, 0]
        }
        
        eg1_edges_layout = [
            ('A1', 'B1'), ('B1', 'B2'), ('B2', 'A2'), ('A2', 'B3'),
            ('B3', 'A3'), ('A3', 'A4'), ('A4', 'B4'), ('B4', 'B5'),
            ('B5', 'A4'), ('A4', 'A5'), ('A5', 'A6'), ('A6', 'B5'),
            ('A6', 'B7'), ('A1', 'A2'), ('B1', 'A2'), ('A1', 'B2')
        ]
        
        eg1_initial_guards = ['A1', 'A2', 'B1', 'A3', 'A4', 'B4', 'B5', 'A6']

        eg1_graph = Graph(
            list(eg1_nodes_layout.keys()),
            eg1_edges_layout,
            layout=eg1_nodes_layout,
            vertex_config={"radius": 0.01},
            edge_config={"color": BLACK, "stroke_width": 3}
        )

        def eg1_create_marker(v_key, is_guard):
            """Helper function to create markers for vertices"""
            pos = eg1_graph.vertices[v_key].get_center()
            circle = Circle(radius=0.07, color=NODE_COLOR, fill_opacity=1).move_to(pos)
            if is_guard:
                guard = ImageMobject("guard.png").scale(0.15).move_to(pos)
                return Group(circle, guard)
            return circle

        eg1_marker_dict = {
            v_key: eg1_create_marker(v_key, v_key in eg1_initial_guards)
            for v_key in eg1_graph.vertices
        }
        eg1_markers = Group(*eg1_marker_dict.values())
        
        eg1_graph_group = Group(eg1_graph, eg1_markers).move_to(UP * 0.5)
        
        # First example. 
        
        # show_initial_graph(self, eg1_graph, eg1_markers)
        # perform_first_attack(self, eg1_graph, eg1_marker_dict, eg1_create_marker)
        # conclude_attack(self, eg1_graph, eg1_marker_dict)
        # perform_second_attack(self, eg1_graph, eg1_marker_dict, eg1_create_marker)
    
        # PART II.
        # Show the EVC inequality 
        # Argue the 2-approximation
             
        # evc_inequality(self)


        # PART III.
        # Go back to the inequality 
        # show the tightness of the upper bound with an example
        # define spartan and give the example of a cycle

        # evc_upper_bound_tight(self)
        # evc_lower_bound_tight(self)

        
        # PART IV. 
        # Complexity results 
        # Show hardness from dominating set 

        # complexity_slide(self)
        np_hard_slide(self)
        
        # PART V. 
        # Structural prelude
        # Define the notion of an elementary graph
        # Example of elementary graphs

        
        # PART VI. 
        # Explain the high-level idea of the elementary characterization


        # PART VII. 
        # EDS Definition and connections with EVC 
                    
        # PART VIII.
        # Show the grid domination proofs from act08.py


        # animate_grid_proof(self, "Theorem 4: Square Grid", get_square_grid, get_square_guard_coords, get_square_neighbors, get_square_move_direction)
        # animate_grid_proof(self, "Theorem 5: Octagonal Grid", get_octagonal_grid, get_octagonal_guard_coords, get_octagonal_neighbors, get_square_move_direction)
        # animate_grid_proof(self, "Theorem 6: Hexagonal Grid", get_hexagonal_grid, get_hexagonal_guard_coords, get_hexagonal_neighbors, get_hexagonal_move_direction, num_attacks=1)
        # animate_grid_proof(self, "Theorem 7: Triangular Grid", get_triangular_grid, get_triangular_guard_coords, get_triangular_neighbors, get_square_move_direction)
        
        self.wait(2)


        # PART IX. 
        # Open Problems and Future Work