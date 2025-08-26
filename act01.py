from manim import *
from manim_slides import Slide

# --- Configuration for colors and styles ---
GUARD_COLOR = "#F59E47"      # Orange for stars
NODE_COLOR = "#5899DA"       # Blue for circles
ATTACK_COLOR = "#D76969"     # Red for the attacked edge
DEFEND_COLOR = "#60A472"     # Green for the defended edge
CAPTION_COLOR = WHITE
DEFAULT_FONT_SIZE = 36


def intro_slide(slide_obj):
    """Display the intro slide with title and subtitle"""
    title = Text("Eternal Games on Graphs", font_size=48, font="Edu NSW ACT Cursive", color=BLACK)
    subtitle = Text("STCS Symposium 2025 · TIFR", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.32)
    subtitle.next_to(title, DOWN, buff=2.5)
    
    slide_obj.wait(1)
    slide_obj.play(FadeIn(title, subtitle))
    slide_obj.next_slide()
    slide_obj.play(FadeOut(title), FadeOut(subtitle))


def opening_slide(slide_obj):
    """Display the opening slide with game description"""
    # Title
    title = Text("Eternal Guarding Games", font_size=170, font="Amsterdam", color=BLACK).scale(0.42)
    title.to_edge(UP, buff=0.7)
    
    # The Players section
    players_header = Text("The Players", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.36)
    players_header.next_to(title, DOWN, buff=0.8)
    
    attacker_text = Text("attacker", font_size=100, font="Heliotrope 3", color="#D76969", slant=ITALIC).scale(0.3)
    and_text = Text(" and ", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.3)
    defender_text = Text("defender", font_size=100, font="Heliotrope 3", color="#60A472", slant=ITALIC).scale(0.3)
    players_line = VGroup(attacker_text, and_text, defender_text).arrange(RIGHT, buff=0.1)
    players_line.next_to(players_header, DOWN, buff=0.3)
    
    # The Playground section
    playground_header = Text("The Playground", font_size=100, font="Heliotrope 3", color="#6C5EBD").scale(0.36)
    playground_header.next_to(players_line, DOWN, buff=0.8)
    
    playground_text = Text("a simple undirected graph, typically connected.", 
                          font_size=100, font="Heliotrope 3", color=BLACK).scale(0.3)
    playground_text.next_to(playground_header, DOWN, buff=0.3)
    
    # Defender POV section
    defender_pov_header = Text("Defender POV", font_size=100, font="Heliotrope 3", color="#60A472").scale(0.36)
    defender_pov_header.next_to(playground_text, DOWN, buff=0.8)
    
    defender_pov_text = Text("defend attacks forever", font_size=100, font="Heliotrope 3", color=BLACK).scale(0.3)
    defender_pov_text.next_to(defender_pov_header, DOWN, buff=0.3)
    
    # Attacker POV section - positioned same as defender POV for morphing
    attacker_pov_header = Text("Attacker POV", font_size=100, font="Heliotrope 3", color="#D76969").scale(0.42)
    attacker_pov_header.move_to(defender_pov_header.get_center())
    
    attacker_pov_text = Text("force an indefensible scenario after a finite sequence of attacks",
                           font_size=100, font="Heliotrope 3", color=BLACK).scale(0.3)
    attacker_pov_text.move_to(defender_pov_text.get_center())
    
    # Animation sequence
    slide_obj.play(FadeIn(title))
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    slide_obj.play(
        FadeIn(players_header),
        FadeIn(players_line)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    slide_obj.play(
        FadeIn(playground_header),
        FadeIn(playground_text)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    slide_obj.play(
        FadeIn(defender_pov_header),
        FadeIn(defender_pov_text)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()
    
    slide_obj.play(
        ReplacementTransform(defender_pov_header, attacker_pov_header),
        ReplacementTransform(defender_pov_text, attacker_pov_text)
    )
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Fade out everything
    slide_obj.play(
        FadeOut(title),
        FadeOut(players_header),
        FadeOut(players_line),
        FadeOut(playground_header),
        FadeOut(playground_text),
        FadeOut(defender_pov_header) if defender_pov_header in slide_obj.mobjects else FadeOut(attacker_pov_header),
        FadeOut(defender_pov_text) if defender_pov_text in slide_obj.mobjects else FadeOut(attacker_pov_text)
    )
    slide_obj.wait(0.5)
    slide_obj.next_slide()


def show_initial_graph(slide_obj, graph, markers):
    """Display the initial graph with guards"""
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
    slide_obj.add(graph, circles)
    slide_obj.wait()  # Pause before proceeding
    slide_obj.next_slide()
    
    # Show guards on next slide and add them to the scene properly
    slide_obj.play(FadeIn(guards), run_time=1.5)
    slide_obj.wait()  # Pause before proceeding
    slide_obj.next_slide()


def perform_first_attack(slide_obj, eg1_graph, eg1_marker_dict, eg1_create_marker):
    """Perform the first attack sequence"""
    attacked_edge_obj = eg1_graph.edges[('A6', 'B7')]
    slide_obj.play(attacked_edge_obj.animate.set_color(ATTACK_COLOR), run_time=1)
    slide_obj.wait(1)
    slide_obj.next_slide()

    from_key, to_key = 'A6', 'B7'
    start_marker = eg1_marker_dict[from_key]
    path_edge = eg1_graph.edges[(from_key, to_key)]
    moving_star = start_marker[1].copy()
    new_circle_A6 = eg1_create_marker(from_key, is_guard=False)
    new_star_B7 = eg1_create_marker(to_key, is_guard=True)
    
    # Remove both the marker group and individual star to prevent ghosts
    slide_obj.remove(start_marker, start_marker[1])
    slide_obj.add(new_circle_A6)
    slide_obj.play(
        attacked_edge_obj.animate.set_color(DEFEND_COLOR),
        MoveAlongPath(moving_star, path_edge), run_time=2
    )
    slide_obj.remove(moving_star)
    slide_obj.add(new_star_B7)
    eg1_marker_dict[from_key] = new_circle_A6
    eg1_marker_dict[to_key] = new_star_B7
    slide_obj.wait(1)
    slide_obj.next_slide()

    vulnerable_edge_obj = eg1_graph.edges[('A5', 'A6')]
    slide_obj.play(
        attacked_edge_obj.animate.set_color(BLACK),
        vulnerable_edge_obj.animate.set_color(ATTACK_COLOR),
        run_time=1
    )
    slide_obj.wait(1)
    slide_obj.next_slide()

    from_key_2, to_key_2 = 'A4', 'A5'
    start_marker_2 = eg1_marker_dict[from_key_2]
    path_edge_2 = eg1_graph.edges[(from_key_2, to_key_2)]
    moving_star_2 = start_marker_2[1].copy()
    new_circle_A4 = eg1_create_marker(from_key_2, is_guard=False)
    new_star_A5 = eg1_create_marker(to_key_2, is_guard=True)

    # Remove both the marker group and individual star to prevent ghosts
    slide_obj.remove(start_marker_2, start_marker_2[1])
    slide_obj.add(new_circle_A4)
    slide_obj.play(
        vulnerable_edge_obj.animate.set_color(DEFEND_COLOR),
        MoveAlongPath(moving_star_2, path_edge_2),
        run_time=2
    )
    slide_obj.remove(moving_star_2)
    slide_obj.add(new_star_A5)
    eg1_marker_dict[from_key_2] = new_circle_A4
    eg1_marker_dict[to_key_2] = new_star_A5
    slide_obj.wait(1)
    slide_obj.next_slide()


def conclude_attack(slide_obj, eg1_graph, eg1_marker_dict):
    """Conclude the attack sequence with edge animations"""
    slide_obj.play(*[edge.animate.set_color(BLACK) for edge in eg1_graph.edges.values()], run_time=1)
    slide_obj.wait(1)
    slide_obj.next_slide()

    for edge_tuple, edge_obj in eg1_graph.edges.items():
        u, v = edge_tuple
        marker_u = eg1_marker_dict.get(u)
        marker_v = eg1_marker_dict.get(v)

        original_edge_color = edge_obj.get_color()
        slide_obj.play(edge_obj.animate.set_color(YELLOW), run_time=0.5)

        guard_to_animate = None
        if marker_u and len(marker_u) > 1:
            guard_to_animate = marker_u[1]
        elif marker_v and len(marker_v) > 1:
            guard_to_animate = marker_v[1]

        if guard_to_animate:
            # Create a shield icon at the same position to emphasize guarding
            shield_icon = ImageMobject("shield.png").scale(0.15).move_to(guard_to_animate.get_center())
            
            # Fade out guard, fade in shield to show edge is protected
            slide_obj.play(
                FadeOut(guard_to_animate, run_time=0.5),
                FadeIn(shield_icon, run_time=0.5)
            )

        slide_obj.wait(0.5)

        if guard_to_animate:
            # Fade back to original guard
            slide_obj.play(
                FadeOut(shield_icon, run_time=0.5),
                FadeIn(guard_to_animate, run_time=0.5)
            )
        
        slide_obj.play(edge_obj.animate.set_color(original_edge_color), run_time=0.5)


def perform_second_attack(slide_obj, eg1_graph, eg1_marker_dict, eg1_create_marker):
    """Second attack sequence: A5->A6 edge attack, followed by cascading defenses"""
    # Attack the A5->A6 edge (single arrow in first screenshot)
    attacked_edge = eg1_graph.edges[('A5', 'A6')]
    slide_obj.play(attacked_edge.animate.set_color(ATTACK_COLOR), run_time=1)
    slide_obj.wait(1)
    slide_obj.next_slide()
    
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
        slide_obj.wait(1)
        return
        
    new_circle_A5 = eg1_create_marker(from_key, is_guard=False)
    new_guard_A6 = eg1_create_marker(to_key, is_guard=True)
    
    # Remove the old marker and guard
    slide_obj.remove(start_marker, start_marker[1])
    slide_obj.add(new_circle_A5)
    
    # Animate the defense
    slide_obj.play(
        attacked_edge.animate.set_color(DEFEND_COLOR),
        MoveAlongPath(moving_guard, path_edge),
        run_time=2
    )
    slide_obj.remove(moving_guard)
    slide_obj.add(new_guard_A6)
    eg1_marker_dict[from_key] = new_circle_A5
    eg1_marker_dict[to_key] = new_guard_A6
    
    # Fade defended edge to black
    slide_obj.play(attacked_edge.animate.set_color(BLACK), run_time=0.5)
    slide_obj.wait(0.5)
    
    # Now A4->A5 edge becomes vulnerable (three arrows in screenshot)
    vulnerable_edge = eg1_graph.edges[('A4', 'A5')]
    slide_obj.play(vulnerable_edge.animate.set_color(ATTACK_COLOR), run_time=1)
    slide_obj.wait(1)
    slide_obj.next_slide()
    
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
        slide_obj.wait(1)
        return
        
    new_circle_A3 = eg1_create_marker(from_key_2, is_guard=False)
    new_guard_A4 = eg1_create_marker(to_key_2, is_guard=True)
    
    # Remove the old marker and guard
    slide_obj.remove(start_marker_2, start_marker_2[1])
    slide_obj.add(new_circle_A3)
    
    # Animate the second defense
    slide_obj.play(
        vulnerable_edge.animate.set_color(DEFEND_COLOR),
        MoveAlongPath(moving_guard_2, path_edge_2),
        run_time=2
    )
    slide_obj.remove(moving_guard_2)
    slide_obj.add(new_guard_A4)
    eg1_marker_dict[from_key_2] = new_circle_A3
    eg1_marker_dict[to_key_2] = new_guard_A4
    
    # Fade defended edge to black
    slide_obj.play(vulnerable_edge.animate.set_color(BLACK), run_time=0.5)
    slide_obj.wait(0.5)
    
    # Finally, B3->A3 edge (third vertical from left) becomes vulnerable
    final_vulnerable_edge = eg1_graph.edges[('B3', 'A3')]
    slide_obj.play(final_vulnerable_edge.animate.set_color(ATTACK_COLOR), run_time=1)
    slide_obj.wait(1)
    slide_obj.next_slide()