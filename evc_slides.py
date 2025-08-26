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
from act04 import complexity_slide, np_hard_slide, np_hard_bipartite_slide
from act05 import cycles_elementary, elementary,easy_forward_direction
from act07 import eg1_redux, perform_vertex_attack, eds_definition

from act08 import (
    animate_grid_proof,
    get_square_grid, get_square_guard_coords, get_square_neighbors, get_square_move_direction,
    get_octagonal_grid, get_octagonal_guard_coords, get_octagonal_neighbors,
    get_hexagonal_grid, get_hexagonal_guard_coords, get_hexagonal_neighbors, get_hexagonal_move_direction,
    get_triangular_grid, get_triangular_guard_coords, get_triangular_neighbors
)

from act09 import summary_slide

# Configure to remove black bars and use white background
config.background_color = WHITE

class Current(Slide):
    def construct(self):
        # Uncomment to use intro slide
        intro_slide(self)
        
        # PART I. 
        # Introduction to the setup with an example.

        # # Display opening slide
        opening_slide(self)
        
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
        
        show_initial_graph(self, eg1_graph, eg1_markers)
        perform_first_attack(self, eg1_graph, eg1_marker_dict, eg1_create_marker)
        conclude_attack(self, eg1_graph, eg1_marker_dict)
        perform_second_attack(self, eg1_graph, eg1_marker_dict, eg1_create_marker)
        
        # Clear the scene after the second attack
        # First collect all objects to fade out
        all_objects_to_remove = []
        
        # Add the graph
        # all_objects_to_remove.append(eg1_graph)
        
        # Add all markers from the dictionary
        for key, marker in eg1_marker_dict.items():
            if isinstance(marker, Group):
                # If it's a group, add all its components
                for component in marker:
                    all_objects_to_remove.append(component)
            else:
                # If it's a single object, add it
                all_objects_to_remove.append(marker)
        
        # Scan the entire scene for any Circle or ImageMobject
        # This catches any objects created during the attack functions
        for mobject in list(self.mobjects):
            if isinstance(mobject, (Circle, ImageMobject, Group)):
                if mobject not in all_objects_to_remove:
                    all_objects_to_remove.append(mobject)
        
        # Create fade out animations for all collected objects
        fade_out_animations = [FadeOut(obj) for obj in all_objects_to_remove if obj in self.mobjects]
        
        # Play all fade out animations
        if fade_out_animations:
            self.play(*fade_out_animations, run_time=1.5)
        
        # Force remove any remaining objects
        self.clear()
        self.wait(0.5)
    
        # PART II.
        # Show the EVC inequality 
        # Argue the 2-approximation             
        
        evc_inequality(self)


        # PART III.
        # Go back to the inequality 
        # show the tightness of the upper bound with an example
        # define spartan and give the example of a cycle

        evc_upper_bound_tight(self)
        evc_lower_bound_tight(self)

        
        # PART IV. 
        # Complexity results 
        # Show hardness from dominating set 

        complexity_slide(self)
        np_hard_slide(self)
        np_hard_bipartite_slide(self)
        
        # PART V. 
        # Structural prelude
        # Define the notion of an elementary graph
        # Example of elementary graphs

        elementary(self)
        easy_forward_direction(self)
        cycles_elementary(self)
        
        # PART VI.
        # Explain the high-level idea of the elementary characterization


        # Recreate the graph and markers for a clean state to avoid ghost guards
        eg1_graph_redux = Graph(
            list(eg1_nodes_layout.keys()),
            eg1_edges_layout,
            layout=eg1_nodes_layout,
            vertex_config={"radius": 0.01},
            edge_config={"color": BLACK, "stroke_width": 3}
        )
        
        # Move the graph to the same position as the original
        eg1_graph_redux.move_to(UP * 0.5)
        
        # Create a new marker function that uses the redux graph
        def eg1_create_marker_redux(v_key, is_guard):
            """Helper function to create markers for vertices using the redux graph"""
            pos = eg1_graph_redux.vertices[v_key].get_center()
            circle = Circle(radius=0.07, color=NODE_COLOR, fill_opacity=1).move_to(pos)
            if is_guard:
                guard = ImageMobject("guard.png").scale(0.15).move_to(pos)
                return Group(circle, guard)
            return circle
        
        # Recreate markers with initial guard positions
        eg1_marker_dict_redux = {
            v_key: eg1_create_marker_redux(v_key, v_key in eg1_initial_guards)
            for v_key in eg1_graph_redux.vertices
        }
        eg1_markers_redux = Group(*eg1_marker_dict_redux.values())
                    
        eg1_redux(self, eg1_graph_redux, eg1_markers_redux)
        perform_vertex_attack(self, eg1_graph_redux, eg1_marker_dict_redux, eg1_create_marker_redux)
        eds_definition(self)
        
        # PART VIII.
        # Show the grid domination proofs from act08.py


        animate_grid_proof(self, "Square Grid", get_square_grid, get_square_guard_coords, get_square_neighbors, get_square_move_direction, num_attacks=4)
        animate_grid_proof(self, "Octagonal Grid", get_octagonal_grid, get_octagonal_guard_coords, get_octagonal_neighbors, get_square_move_direction, num_attacks=8)
        animate_grid_proof(self, "Hexagonal Grid", get_hexagonal_grid, get_hexagonal_guard_coords, get_hexagonal_neighbors, get_hexagonal_move_direction, num_attacks=1)
        animate_grid_proof(self, "Triangular Grid", get_triangular_grid, get_triangular_guard_coords, get_triangular_neighbors, get_square_move_direction, num_attacks=6)
        
        # # self.wait(2)


        # PART IX. 
        # Open Problems and Future Work

        summary_slide(self)