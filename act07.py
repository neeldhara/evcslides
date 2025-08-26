from manim import *
from manim_slides import Slide
import math

def eg1_redux(slide_obj, graph, markers):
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
    # Ensure all edges are reset to black (clear any residual highlights)
    for e in graph.edges.values():
        e.set_color(BLACK)
        e.set_stroke(width=3)
    slide_obj.wait()  # Pause before proceeding
    slide_obj.next_slide()
    
    # Show guards on next slide and add them to the scene properly
    slide_obj.play(FadeIn(guards), run_time=1.5)
    slide_obj.wait()  # Pause before proceeding
    slide_obj.next_slide()


def perform_vertex_attack(slide_obj, eg1_graph, eg1_marker_dict, eg1_create_marker):
    """Perform vertex attack: Turn B7 red, then move guard from A6 to cover it"""
    
    # Import colors from act01 if not already available
    ATTACK_COLOR = "#D76969"     # Red for the attacked vertex
    DEFEND_COLOR = "#60A472"     # Green for the defended edge
    
    # Turn the last vertex on the bottom row (B7) red
    attacked_vertex = 'B7'
    vertex_marker = eg1_marker_dict.get(attacked_vertex)
    
    # If B7 doesn't have a marker yet, create one
    if vertex_marker is None:
        vertex_marker = eg1_create_marker(attacked_vertex, is_guard=False)
        eg1_marker_dict[attacked_vertex] = vertex_marker
        slide_obj.add(vertex_marker)
    
    # Turn B7 red to indicate it's being attacked
    if isinstance(vertex_marker, Group):
        # If it's a group (has a circle), animate the circle
        slide_obj.play(vertex_marker[0].animate.set_color(ATTACK_COLOR).scale(1.5), run_time=1)
    else:
        # If it's just a circle, animate it directly
        slide_obj.play(vertex_marker.animate.set_color(ATTACK_COLOR).scale(1.5), run_time=1)
    
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Move the last guard on the top row (A6) down to cover B7
    from_key, to_key = 'A6', 'B7'
    start_marker = eg1_marker_dict[from_key]
    
    # Check if A6 has a guard
    if isinstance(start_marker, Group) and len(start_marker) > 1:
        # Get the edge connecting A6 to B7
        if (from_key, to_key) in eg1_graph.edges:
            path_edge = eg1_graph.edges[(from_key, to_key)]
        elif (to_key, from_key) in eg1_graph.edges:
            path_edge = eg1_graph.edges[(to_key, from_key)]
        else:
            # If no direct edge, create a straight line path
            from manim import Line
            path_edge = Line(
                eg1_graph.vertices[from_key].get_center(),
                eg1_graph.vertices[to_key].get_center()
            )
        
        # Use the actual guard object from A6 (avoid duplicates)
        moving_guard = start_marker[1]
        
        # Create new circle for A6 (without guard)
        new_circle_A6 = eg1_create_marker(from_key, is_guard=False)
        
        # Remove only the circle at A6 (keep the guard to animate)
        if isinstance(start_marker, Group) and len(start_marker) > 0:
            circle_A6 = start_marker[0]
            if circle_A6 in slide_obj.mobjects:
                slide_obj.remove(circle_A6)
        else:
            if start_marker in slide_obj.mobjects:
                slide_obj.remove(start_marker)
        
        # Add the new circle at A6 immediately
        slide_obj.add(new_circle_A6)
        
        # Animate the guard moving from A6 to B7
        # The attacked vertex B7 will turn green to show it's being defended
        animations = [MoveAlongPath(moving_guard, path_edge)]
        
        # Fade the red vertex to green (defended color) and scale back to normal
        if isinstance(vertex_marker, Group):
            animations.append(vertex_marker[0].animate.set_color(DEFEND_COLOR).scale(1/1.5))
        else:
            animations.append(vertex_marker.animate.set_color(DEFEND_COLOR).scale(1/1.5))
        
        slide_obj.play(*animations, run_time=2)
        
        # Ensure no edges remain highlighted (e.g., remove any red vertical edge)
        edge_reset_anims = []
        for e in eg1_graph.edges.values():
            edge_reset_anims.append(e.animate.set_color(BLACK).set_stroke(width=3))
        if edge_reset_anims:
            slide_obj.play(*edge_reset_anims, run_time=0.3)
        
        # Now remove the old B7 marker (just the circle) after the animation
        if vertex_marker:
            slide_obj.remove(vertex_marker)
        
        # Do not remove the moving guard; it is now at B7
        # Remove the old B7 marker (just the circle) after the animation
        if vertex_marker:
            slide_obj.remove(vertex_marker)
        
        # Create a new circle at B7 and group it with the moved guard
        new_circle_B7 = eg1_create_marker(to_key, is_guard=False)
        slide_obj.add(new_circle_B7)
        new_marker_B7 = Group(new_circle_B7, moving_guard)
        
        # Update the marker dictionary
        eg1_marker_dict[from_key] = new_circle_A6
        eg1_marker_dict[to_key] = new_marker_B7

        # Safety cleanup: ensure no extra guard remains at A6
        a6_center = eg1_graph.vertices[from_key].get_center()
        # Remove any top-level guard image left near A6
        for mob in list(slide_obj.mobjects):
            if isinstance(mob, ImageMobject):
                try:
                    if math.dist(mob.get_center(), a6_center) < 0.2:
                        slide_obj.remove(mob)
                except Exception:
                    pass
            # Also scan nested groups and remove any guard image near A6
            if isinstance(mob, (Group, VGroup)) and hasattr(mob, "submobjects"):
                for child in list(mob.submobjects):
                    if isinstance(child, ImageMobject):
                        try:
                            if math.dist(child.get_center(), a6_center) < 0.2:
                                mob.remove(child)
                        except Exception:
                            pass
        
        slide_obj.wait(1)
        slide_obj.next_slide()
        
        # Collect ALL fade animations to play at once
        fade_out_animations = []
        
        # Fade away guards at the leftmost vertices (A1 and B1)
        if 'A1' in eg1_marker_dict:
            marker_A1 = eg1_marker_dict['A1']
            if isinstance(marker_A1, Group) and len(marker_A1) > 1:
                fade_out_animations.append(FadeOut(marker_A1[1]))
        
        if 'B1' in eg1_marker_dict:
            marker_B1 = eg1_marker_dict['B1']
            if isinstance(marker_B1, Group) and len(marker_B1) > 1:
                fade_out_animations.append(FadeOut(marker_B1[1]))
        
        # Play the guard fade animations if there are any
        if fade_out_animations:
            slide_obj.play(*fade_out_animations, run_time=1.5)
            slide_obj.next_slide()
        
        # Now fade out EVERYTHING at once
        final_fade_animations = []
        
        # Fade out the graph (edges and vertices)
        final_fade_animations.append(FadeOut(eg1_graph))
        
        # Fade out all markers (both circles and guards)
        for key, marker in eg1_marker_dict.items():
            if isinstance(marker, Group):
                # If it's a group, fade out all its components
                for component in marker:
                    if component in slide_obj.mobjects:
                        final_fade_animations.append(FadeOut(component))
            else:
                # If it's a single object (circle), fade it out
                if marker in slide_obj.mobjects:
                    final_fade_animations.append(FadeOut(marker))
        
        # Also fade out any remaining mobjects that might be circles or guards
        for mobject in slide_obj.mobjects:
            if isinstance(mobject, (Circle, ImageMobject)):
                if mobject not in [anim.mobject for anim in final_fade_animations]:
                    final_fade_animations.append(FadeOut(mobject))
        
        # Play all fade out animations at once
        if final_fade_animations:
            slide_obj.play(*final_fade_animations, run_time=1.5)
            slide_obj.wait(0.5)
    else:
        # A6 doesn't have a guard, just show a message or wait
        slide_obj.next_slide()
    

def eds_definition(slide_obj):
    """Display the EDS definition and its connection with EVC"""
    # Scene 1: Definition
    # Create the definition title
    definition_title = Text("Eternal Domination Number", font_size=100, font="Amsterdam", color=BLACK, weight=BOLD).scale(0.5)
    definition_title.move_to(UP * 3)
    
    # Create the inequality equation
    inequality = MathTex(
        r"\gamma(G)", r"\leq", r"\gamma_\infty^m(G)", r"\leq",
        r"\alpha(G)", r"\leq", r"\gamma_\infty(G)", r"\leq", r"\theta(G)",
        color=BLACK
    ).scale(1.2)
    inequality.move_to(ORIGIN)
    
    # Create the meaning texts
    meanings = [
        ("domination number", 0),  # γ(G)
        ("m-eternal domination number", 2),  # γ∞^m(G)
        ("independence number", 4),  # α(G)
        ("eternal domination number", 6),  # γ∞(G)
        ("clique-covering number", 8)  # θ(G)
    ]
    
    # Display title and inequality
    slide_obj.play(FadeIn(definition_title))
    slide_obj.wait(0.5)
    slide_obj.play(FadeIn(inequality))
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Loop through each term and show its meaning
    current_text = None
    for meaning, index in meanings:
        # Create the meaning text
        meaning_text = Text(
            meaning,
            font="Heliotrope 3",
            font_size=100,
            color=BLACK
        ).scale(0.32)
        meaning_text.move_to(DOWN * 2.5)
        
        # Highlight the current term in the inequality
        highlight_box = SurroundingRectangle(
            inequality[index],
            color="#60A472",  # Green color for highlight
            buff=0.1
        )
        
        # If there's a previous text, replace it; otherwise just fade in
        if current_text is None:
            slide_obj.play(
                FadeIn(meaning_text),
                Create(highlight_box)
            )
            current_text = meaning_text
            current_highlight = highlight_box
        else:
            slide_obj.play(
                ReplacementTransform(current_text, meaning_text),
                ReplacementTransform(current_highlight, highlight_box)
            )
            current_text = meaning_text
            current_highlight = highlight_box
        
        slide_obj.wait(1.5)
        slide_obj.next_slide()
    
    # Fade out everything
    slide_obj.play(
        FadeOut(definition_title),
        FadeOut(inequality),
        FadeOut(current_text),
        FadeOut(current_highlight)
    )
    slide_obj.wait(0.5)