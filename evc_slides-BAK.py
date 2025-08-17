from manim import *
from manim_slides import Slide
from manim.utils.space_ops import rotate_vector

# Configure to remove black bars and use white background
config.background_color = WHITE
# --- Configuration for colors and styles to match the image ---
GUARD_COLOR = "#F59E47"      # Orange for stars
NODE_COLOR = "#5899DA"       # Blue for circles
ATTACK_COLOR = "#D76969"     # Red for the attacked edge
DEFEND_COLOR = "#60A472"     # Green for the defended edge
CAPTION_COLOR = WHITE
DEFAULT_FONT_SIZE = 36

class Current(Slide):
    def intro_slide(self):
        title = Text("Eternal Games on Graphs", font_size=48, font="Edu NSW ACT Cursive", color=BLACK)
        subtitle = Text("STCS Symposium 2025 · TIFR", font_size=42, font="Heliotrope 3", color=BLACK)
        subtitle.next_to(title, DOWN, buff=2)
        
        self.wait(1)
        self.play(FadeIn(title,subtitle))
        self.next_slide()
        self.play(FadeOut(title), FadeOut(subtitle))

    def opening_slide(self):
        line1 = Text("Eternal Vertex Cover", font_size=40, font="Heliotrope 3", color=BLACK)



    def show_initial_graph(self, graph, markers):
        # Separate markers into circles (nodes) and guards
        circles = Group()
        guards = Group()
        
        for marker in markers:
            if isinstance(marker, Group) and len(marker) > 1:
                circles.add(marker[0])  # Circle
                guards.add(marker[1])    # Guard
            else:
                circles.add(marker)     # Just circle
        
        # Show graph and circles instantly
        self.add(graph, circles)
        self.wait()  # Pause before proceeding
        self.next_slide()
        
        # Show guards on next slide and add them to the scene properly
        self.play(FadeIn(guards), run_time=1.5)
        self.wait()  # Pause before proceeding
        self.next_slide()

    def perform_first_attack(self, eg1_graph, eg1_marker_dict, eg1_create_marker):
        attacked_edge_obj = eg1_graph.edges[('A6', 'B7')]
        self.play(attacked_edge_obj.animate.set_color(ATTACK_COLOR), run_time=1)
        self.wait(1)
        self.next_slide()

        from_key, to_key = 'A6', 'B7'
        start_marker = eg1_marker_dict[from_key]
        path_edge = eg1_graph.edges[(from_key, to_key)]
        moving_star = start_marker[1].copy()
        new_circle_A6 = eg1_create_marker(from_key, is_guard=False)
        new_star_B7 = eg1_create_marker(to_key, is_guard=True)
        
        # Remove both the marker group and individual star to prevent ghosts
        self.remove(start_marker, start_marker[1])
        self.add(new_circle_A6)
        self.play(
            attacked_edge_obj.animate.set_color(DEFEND_COLOR),
            MoveAlongPath(moving_star, path_edge), run_time=2
        )
        self.remove(moving_star)
        self.add(new_star_B7)
        eg1_marker_dict[from_key] = new_circle_A6
        eg1_marker_dict[to_key] = new_star_B7
        self.wait(1)
        self.next_slide()

        vulnerable_edge_obj = eg1_graph.edges[('A5', 'A6')]
        self.play(
            attacked_edge_obj.animate.set_color(BLACK),
            vulnerable_edge_obj.animate.set_color(ATTACK_COLOR),
            run_time=1
        )
        self.wait(1)
        self.next_slide()

        from_key_2, to_key_2 = 'A4', 'A5'
        start_marker_2 = eg1_marker_dict[from_key_2]
        path_edge_2 = eg1_graph.edges[(from_key_2, to_key_2)]
        moving_star_2 = start_marker_2[1].copy()
        new_circle_A4 = eg1_create_marker(from_key_2, is_guard=False)
        new_star_A5 = eg1_create_marker(to_key_2, is_guard=True)

        # Remove both the marker group and individual star to prevent ghosts
        self.remove(start_marker_2, start_marker_2[1])
        self.add(new_circle_A4)
        self.play(
            vulnerable_edge_obj.animate.set_color(DEFEND_COLOR),
            MoveAlongPath(moving_star_2, path_edge_2),
            run_time=2
        )
        self.remove(moving_star_2)
        self.add(new_star_A5)
        eg1_marker_dict[from_key_2] = new_circle_A4
        eg1_marker_dict[to_key_2] = new_star_A5
        self.wait(1)
        self.next_slide()

    def conclude_attack(self, eg1_graph, eg1_marker_dict):
        self.play(*[edge.animate.set_color(BLACK) for edge in eg1_graph.edges.values()], run_time=1)
        self.wait(1)
        self.next_slide()

        for edge_tuple, edge_obj in eg1_graph.edges.items():
            u, v = edge_tuple
            marker_u = eg1_marker_dict.get(u)
            marker_v = eg1_marker_dict.get(v)

            original_edge_color = edge_obj.get_color()
            self.play(edge_obj.animate.set_color(YELLOW), run_time=0.5)

            guard_to_animate = None
            if marker_u and len(marker_u) > 1:
                guard_to_animate = marker_u[1]
            elif marker_v and len(marker_v) > 1:
                guard_to_animate = marker_v[1]

            if guard_to_animate:
                # Create a shield icon at the same position to emphasize guarding
                shield_icon = ImageMobject("shield.png").scale(0.15).move_to(guard_to_animate.get_center())
                
                # Fade out guard, fade in shield to show edge is protected
                self.play(
                    FadeOut(guard_to_animate, run_time=0.5),
                    FadeIn(shield_icon, run_time=0.5)
                )

            self.wait(0.5)

            if guard_to_animate:
                # Fade back to original guard
                self.play(
                    FadeOut(shield_icon, run_time=0.5),
                    FadeIn(guard_to_animate, run_time=0.5)
                )
            
            self.play(edge_obj.animate.set_color(original_edge_color), run_time=0.5)

        self.next_slide()

    def perform_second_attack(self, eg1_graph, eg1_marker_dict, eg1_create_marker):
        """Second attack sequence: A5->A6 edge attack, followed by cascading defenses"""
        # Attack the A5->A6 edge (single arrow in first screenshot)
        attacked_edge = eg1_graph.edges[('A5', 'A6')]
        self.play(attacked_edge.animate.set_color(ATTACK_COLOR), run_time=1)
        self.wait(1)
        self.next_slide()
        
        # First defense: Move guard from A6 to defend (A6 already has a guard from first attack)
        # Since A5 has a guard after first attack, move it to A6
        from_key, to_key = 'A5', 'A6'
        start_marker = eg1_marker_dict[from_key]
        path_edge = eg1_graph.edges[(from_key, to_key)]
        
        # Check if A5 has a guard (it should after first attack)
        if isinstance(start_marker, Group) and len(start_marker) > 1:
            moving_guard = start_marker[1].copy()
        else:
            # If A5 doesn't have a guard, skip this defense
            self.wait(1)
            return
            
        new_circle_A5 = eg1_create_marker(from_key, is_guard=False)
        new_guard_A6 = eg1_create_marker(to_key, is_guard=True)
        
        # Remove the old marker and guard
        self.remove(start_marker, start_marker[1])
        self.add(new_circle_A5)
        
        # Animate the defense
        self.play(
            attacked_edge.animate.set_color(DEFEND_COLOR),
            MoveAlongPath(moving_guard, path_edge),
            run_time=2
        )
        self.remove(moving_guard)
        self.add(new_guard_A6)
        eg1_marker_dict[from_key] = new_circle_A5
        eg1_marker_dict[to_key] = new_guard_A6
        
        # Fade defended edge to black
        self.play(attacked_edge.animate.set_color(BLACK), run_time=0.5)
        self.next_slide()
        
        # Now A4->A5 edge becomes vulnerable (three arrows in screenshot)
        vulnerable_edge = eg1_graph.edges[('A4', 'A5')]
        self.play(vulnerable_edge.animate.set_color(ATTACK_COLOR), run_time=1)
        self.next_slide()
        
        # Second defense: Move guard from A3 to A4
        # A3 should still have its initial guard
        from_key_2, to_key_2 = 'A3', 'A4'
        start_marker_2 = eg1_marker_dict[from_key_2]
        path_edge_2 = eg1_graph.edges[(from_key_2, to_key_2)]
        
        # Check if A3 has a guard
        if isinstance(start_marker_2, Group) and len(start_marker_2) > 1:
            moving_guard_2 = start_marker_2[1].copy()
        else:
            # If A3 doesn't have a guard, skip this defense
            self.wait(1)
            return
            
        new_circle_A3 = eg1_create_marker(from_key_2, is_guard=False)
        new_guard_A4 = eg1_create_marker(to_key_2, is_guard=True)
        
        # Remove the old marker and guard
        self.remove(start_marker_2, start_marker_2[1])
        self.add(new_circle_A3)
        
        # Animate the second defense
        self.play(
            vulnerable_edge.animate.set_color(DEFEND_COLOR),
            MoveAlongPath(moving_guard_2, path_edge_2),
            run_time=2
        )
        self.remove(moving_guard_2)
        self.add(new_guard_A4)
        eg1_marker_dict[from_key_2] = new_circle_A3
        eg1_marker_dict[to_key_2] = new_guard_A4
        
        # Fade defended edge to black
        self.play(vulnerable_edge.animate.set_color(BLACK), run_time=0.5)
        self.next_slide()
        
        # Finally, A3->A4 edge (third vertical from left) becomes vulnerable
        final_vulnerable_edge = eg1_graph.edges[('B3', 'A3')]
        self.play(final_vulnerable_edge.animate.set_color(ATTACK_COLOR), run_time=1)
        self.next_slide()

    def construct(self):
        # self.intro_slide()
        

        ##############################
        # Example 1: Initial graph setup with nodes, edges, and guards
        ##############################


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
        
        self.opening_slide()

        # self.show_initial_graph(eg1_graph, eg1_markers)
        # self.perform_first_attack(eg1_graph, eg1_marker_dict, eg1_create_marker)
        # self.conclude_attack(eg1_graph, eg1_marker_dict)
        # self.perform_second_attack(eg1_graph, eg1_marker_dict, eg1_create_marker)


        
        self.wait(1)