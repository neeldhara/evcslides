from manim import *
from manim_slides import Slide


def partition_guards(guards, move_directions, new_guard_coords, dot_x_range, dot_y_range):
    staying_guards = VGroup()
    exiting_guards = VGroup()

    for guard in guards:
        pos = (round(guard.get_center()[0]), round(guard.get_center()[1]))
        if isinstance(move_directions, dict):
            dx, dy = move_directions.get(pos, (0,0))
        else:
            dx, dy, _ = move_directions
        
        new_pos_x = pos[0] + dx
        new_pos_y = pos[1] + dy

        if int(round(new_pos_x)) in dot_x_range and int(round(new_pos_y)) in dot_y_range:
            staying_guards.add(guard)
        else:
            exiting_guards.add(guard)

    entering_coords = set()
    new_visible_coords = {(x, y) for x, y in new_guard_coords if x in dot_x_range and y in dot_y_range}

    for x_new, y_new in new_visible_coords:
        if isinstance(move_directions, dict):
            is_old_pos_visible = False
            # Reverse lookup to find the original position
            for old_pos, move in move_directions.items():
                if old_pos[0] + move[0] == x_new and old_pos[1] + move[1] == y_new:
                    if old_pos[0] in dot_x_range and old_pos[1] in dot_y_range:
                       is_old_pos_visible = True
                       break
            if not is_old_pos_visible:
                entering_coords.add((x_new, y_new))
        else:
            dx, dy, _ = move_directions
            x_old, y_old = x_new - dx, y_new - dy
            if not (int(round(x_old)) in dot_x_range and int(round(y_old)) in dot_y_range):
                entering_coords.add((x_new, y_new))

    entering_guards = VGroup(*[Dot(point=[x, y, 0], radius=0.08 * 1.2, color=GREEN_D) for x, y in entering_coords])
    return staying_guards, exiting_guards, entering_guards

## SQUARE GRID (Theorem 4)
def get_square_grid():
    dot_x_range, dot_y_range = range(-6, 7), range(-3, 4)
    grid_width, grid_height = dot_x_range.stop - dot_x_range.start, dot_y_range.stop - dot_y_range.start
    bounding_rect = Rectangle(width=grid_width, height=grid_height, stroke_color=BLACK, stroke_width=3)
    grid_lines = NumberPlane(
        x_range=[dot_x_range.start - 0.5, dot_x_range.stop - 0.5, 1],
        y_range=[dot_y_range.start - 0.5, dot_y_range.stop - 0.5, 1],
        x_length=grid_width, y_length=grid_height,
        background_line_style={"stroke_color": GRAY, "stroke_width": 2, "stroke_opacity": 0.6}
    )
    dots = VGroup(*[Dot(point=[x, y, 0], radius=0.08, color=BLACK) for x in dot_x_range for y in dot_y_range])
    return {"bounding_rect": bounding_rect, "grid_lines": grid_lines, "dots": dots, "dot_x_range": dot_x_range, "dot_y_range": dot_y_range}

def get_square_guard_coords():
    coords = set()
    for a in range(-10, 11):
        for b in range(-10, 11):
            coords.add((a * 2 + b * (-1), a * 1 + b * 2))
    return coords

def get_square_neighbors(pos):
    x, y = pos
    return [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]

def get_square_move_direction(attack_pos, guard_pos, all_guards, i=0):
    return np.array([attack_pos[0] - guard_pos[0], attack_pos[1] - guard_pos[1], 0])

## OCTAGONAL GRID (Theorem 5)
def get_octagonal_grid():
    res = get_square_grid()
    diagonals = VGroup()
    for x in res["dot_x_range"]:
        for y in res["dot_y_range"]:
            if x + 1 in res["dot_x_range"] and y + 1 in res["dot_y_range"]:
                diagonals.add(Line([x, y, 0], [x + 1, y + 1, 0], stroke_color=GRAY, stroke_width=2, stroke_opacity=0.6))
            if x + 1 in res["dot_x_range"] and y - 1 in res["dot_y_range"]:
                diagonals.add(Line([x, y, 0], [x + 1, y - 1, 0], stroke_color=GRAY, stroke_width=2, stroke_opacity=0.6))
    res["grid_lines"].add(diagonals)
    return res

def get_octagonal_guard_coords():
    coords = set()
    for a in range(-5, 6):
        for b in range(-5, 6):
            coords.add((a * 3, b * 3))
    return coords

def get_octagonal_neighbors(pos):
    x, y = pos
    return get_square_neighbors(pos) + [(x + 1, y + 1), (x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1)]

## HEXAGONAL GRID (Theorem 6)
def get_hexagonal_grid():
    res = get_square_grid()
    hex_lines = VGroup()
    dots = VGroup()
    for x in res["dot_x_range"]:
        for y in res["dot_y_range"]:
            dots.add(Dot(point=[x, y, 0], radius=0.08, color=BLACK))
            if y + 1 in res["dot_y_range"]:
                hex_lines.add(Line([x, y, 0], [x, y + 1, 0], stroke_color=GRAY, stroke_width=2, stroke_opacity=0.6))
            if (x + y) % 2 == 0:
                if x + 1 in res["dot_x_range"]:
                    hex_lines.add(Line([x, y, 0], [x + 1, y, 0], stroke_color=GRAY, stroke_width=2, stroke_opacity=0.6))
            else:
                if x - 1 in res["dot_x_range"]:
                    hex_lines.add(Line([x, y, 0], [x - 1, y, 0], stroke_color=GRAY, stroke_width=2, stroke_opacity=0.6))
    res["grid_lines"] = hex_lines
    res["dots"] = dots
    return res

def get_hexagonal_guard_coords():
    """
    Initial guard positions (green dots) exactly as specified by the user for the hex grid demo.
    Coordinates are integer (x, y) with x in [-6..6], y in [-3..3].
    """
    return {
        # y = 3
        (-2, 3), (-1, 3), (6, 3),

        # y = 2
        (-6, 2), (2, 2), (1, 2),

        # y = 1
        (-4, 1), (-3, 1), (4, 1), (5, 1),

        # y = 0
        (-1, 0), (0, 0),

        # y = -1
        (-6, -1), (-5, -1), (2, -1), (1, -1),

        # y = -2
        (-3, -2), (-2, -2), (5, -2), (6, -2),

        # y = -3
        (0, -3), (1, -3),
    }

def get_hexagonal_neighbors(pos):
    x, y = pos
    neighbors = [(x, y + 1), (x, y - 1)]
    if (x + y) % 2 == 0:
        neighbors.append((x + 1, y))
    else:
        neighbors.append((x - 1, y))
    return neighbors

def get_hexagonal_move_direction(attack_pos, guard_pos, all_guards, i=0):
    # For hexagonal grid, use a simple translation that maintains the dominating set
    # Move all guards in the same direction as needed to defend the attack
    ax, ay = attack_pos
    gx, gy = guard_pos
    
    # The direction of movement is from the defending guard to the attacked vertex
    dx = ax - gx
    dy = ay - gy
    
    # This (dx, dy) is a valid move vector on the hexagonal grid because
    # the attacked vertex is a neighbor of the guard.
    
    # Apply the same movement to all guards to translate the entire dominating set
    if i == 0:
        # Exact per-guard movement map for a single attack at (-2, 1),
        # carefully aligned to match the arrows in the provided image.
        # Looking at the image from left to right, top to bottom:
        moves = {
            # Row y = 3 (not visible in our grid range)
            (-2, 3): (0, 0),   # No movement shown
            (-1, 3): (0, 0),   # No movement shown
            (6, 3): (0, 0),    # No movement shown
            
            # Row y = 2
            (-6, 2): (1, 0),   # Arrow pointing right
            (1, 2): (0, 1),    # Arrow pointing up
            (2, 2): (1, 0),    # Arrow pointing right
            
            # Row y = 1 (row with the red attack dot at (-2, 1))
            (-4, 1): (0, 1),   # Arrow pointing up
            (-3, 1): (1, 0),   # Arrow pointing right (to defend the attack)
            (4, 1): (0, 1),    # Arrow pointing up
            (5, 1): (1, 0),    # Arrow pointing right
            
            # Row y = 0
            (-1, 0): (0, 1),   # Arrow pointing up
            (0, 0): (1, 0),    # Arrow pointing right
            
            # Row y = -1
            (-6, -1): (0, 1),  # Arrow pointing up
            (-5, -1): (1, 0),  # Arrow pointing right
            (1, -1): (0, 1),   # Arrow pointing up
            (2, -1): (1, 0),   # Arrow pointing right
            
            # Row y = -2
            (-3, -2): (0, 1),  # Arrow pointing up
            (-2, -2): (1, 0),  # Arrow pointing right
            (5, -2): (0, 1),   # Arrow pointing up
            (6, -2): (1, 0),   # Arrow pointing right
            
            # Row y = -3
            (0, -3): (0, 1),   # Arrow pointing up
            (1, -3): (1, 0),   # Arrow pointing right
        }

        # For any guard not in the moves dictionary, they don't move (0, 0)
        # This ensures all guards are accounted for
        return moves
    else:
        # For subsequent attacks, all guards move by the same vector
        return np.array([dx, dy, 0])

## TRIANGULAR GRID (Theorem 7)
def get_triangular_grid():
    res = get_square_grid()
    diagonals = VGroup()
    for x in res["dot_x_range"]:
        for y in res["dot_y_range"]:
            if x + 1 in res["dot_x_range"] and y + 1 in res["dot_y_range"]:
                 diagonals.add(Line([x, y, 0], [x + 1, y + 1, 0], stroke_color=GRAY, stroke_width=2, stroke_opacity=0.6))
    res["grid_lines"].add(diagonals)
    return res

def get_triangular_guard_coords():
    coords = set()
    q = [(0,0)]
    visited = set([(0,0)])
    base_vectors = [(3, 1), (-1, 2), (-3, -1), (1, -2)]
    head = 0
    while head < len(q):
        x, y = q[head]; head += 1
        if abs(x) > 15 or abs(y) > 15: continue
        coords.add((x,y))
        for dx, dy in base_vectors:
            nx, ny = x + dx, y + dy
            if (nx, ny) not in visited:
                visited.add((nx, ny)); q.append((nx, ny))
    return coords

def get_triangular_neighbors(pos):
    x, y = pos
    return get_square_neighbors(pos) + [(x + 1, y + 1), (x - 1, y - 1)]

# --- Generic Animation Function ---
def animate_grid_proof(slide_obj, title_text, get_grid_and_dots, get_guard_coords, get_neighbors, get_move_direction, num_attacks=3):
    # Show title centered at origin on its own slide
    title = Text(title_text, color=BLACK, weight=BOLD).scale(1.0).move_to(ORIGIN)
    slide_obj.play(Write(title))
    slide_obj.next_slide()

    grid_objects = get_grid_and_dots()
    bounding_rect, grid_lines, dots = grid_objects["bounding_rect"], grid_objects["grid_lines"], grid_objects["dots"]
    dot_x_range, dot_y_range = grid_objects["dot_x_range"], grid_objects["dot_y_range"]
    dot_radius = 0.08
    coord_labels = None

    # Fade out title and fade in grid
    slide_obj.play(
        FadeOut(title),
        FadeIn(bounding_rect),
        FadeIn(grid_lines),
        FadeIn(dots)
    )
    slide_obj.next_slide()

    guard_coords = get_guard_coords()
    visible_guard_coords = {(x, y) for x, y in guard_coords if x in dot_x_range and y in dot_y_range}
    guards = VGroup(*[Dot(point=[x, y, 0], radius=dot_radius * 1.2, color=GREEN_D) for x, y in visible_guard_coords])
    slide_obj.play(FadeIn(guards))
    # Optional coordinate overlay for verification (enabled for Hexagonal Grid request)
    if "Hexagonal Grid" in title_text:
        coord_labels = VGroup()
        for dot in dots:
            x_c = round(dot.get_center()[0])
            y_c = round(dot.get_center()[1])
            label = Text(f"({x_c},{y_c})", color=GRAY, font_size=36).scale(0.25)
            label.move_to(dot.get_center()).shift(DOWN * 0.22)
            coord_labels.add(label)
        slide_obj.play(FadeIn(coord_labels), run_time=0.5)
    slide_obj.next_slide()
    
    # --- Demonstrate domination by highlighting neighbors ---
    # Create groups to hold all blue overlay elements
    all_blue_edges = VGroup()
    all_blue_circles = VGroup()
    
    # Loop over each guard and highlight its neighbors one by one
    for guard in guards:
        guard_x = round(guard.get_center()[0])
        guard_y = round(guard.get_center()[1])
        guard_pos = (guard_x, guard_y)
        
        # Create temporary groups for this guard's elements
        guard_edges = VGroup()
        guard_circles = VGroup()
        
        # Get neighbors based on the grid type
        neighbors = get_neighbors(guard_pos)
        
        for neighbor_x, neighbor_y in neighbors:
            # Check if neighbor is within the visible grid
            if neighbor_x in dot_x_range and neighbor_y in dot_y_range:
                # Draw a blue edge from guard to neighbor
                edge = Line(
                    start=[guard_x, guard_y, 0],
                    end=[neighbor_x, neighbor_y, 0],
                    stroke_color=BLUE,
                    stroke_width=3,
                    z_index=1
                )
                guard_edges.add(edge)
                all_blue_edges.add(edge)
                
                # Add a blue circle on top of the neighbor
                blue_circle = Circle(
                    radius=dot_radius,
                    fill_color=BLUE,
                    fill_opacity=0.7,
                    stroke_color=BLUE,
                    stroke_width=1,
                    z_index=2
                )
                blue_circle.move_to([neighbor_x, neighbor_y, 0])
                guard_circles.add(blue_circle)
                all_blue_circles.add(blue_circle)
        
        # Fade in this guard's blue elements one by one
        if len(guard_edges) > 0:
            slide_obj.play(
                FadeIn(guard_edges),
                FadeIn(guard_circles),
                run_time=0.15
            )
    
    slide_obj.wait(1)
    slide_obj.next_slide()
    
    # Fade out all blue elements at once
    slide_obj.play(
        FadeOut(all_blue_edges),
        FadeOut(all_blue_circles),
        run_time=1
    )
    slide_obj.next_slide()

    # Pre-select attack positions to demonstrate different movement directions
    # These are chosen to look random but actually demonstrate all directions
    attack_positions = get_attack_positions(title_text, dot_x_range, dot_y_range, num_attacks)
    
    attacked_dots_indices = set()
    for i in range(num_attacks):
        current_guard_positions = {(round(g.get_center()[0]), round(g.get_center()[1])) for g in guards}
        
        # Helper to check if a position has at least one guard neighbor
        def has_guard_neighbor(pos):
            neighbors = get_neighbors(pos)
            return any(n in current_guard_positions for n in neighbors)
        
        # Find the attack position for this iteration
        attack_pos = None
        for pos in attack_positions[i:] + attack_positions[:i]:  # Rotate through positions if needed
            # Find the corresponding dot index
            dot_idx = None
            for idx, dot in enumerate(dots):
                dot_pos = (round(dot.get_center()[0]), round(dot.get_center()[1]))
                if dot_pos == pos and idx not in attacked_dots_indices:
                    if dot_pos not in current_guard_positions and has_guard_neighbor(dot_pos):
                        dot_idx = idx
                        attack_pos = pos
                        break
            if dot_idx is not None:
                attacked_dot_idx = dot_idx
                break
        
        # Fallback to finding any valid attack if pre-selected positions don't work
        if attack_pos is None:
            possible_attack_indices = [
                idx for idx, dot in enumerate(dots)
                if (round(dot.get_center()[0]), round(dot.get_center()[1])) not in current_guard_positions
                and idx not in attacked_dots_indices
                and has_guard_neighbor((round(dot.get_center()[0]), round(dot.get_center()[1])))
            ]
            if not possible_attack_indices:
                attacked_dots_indices.clear()
                possible_attack_indices = [
                    idx for idx, dot in enumerate(dots)
                    if (round(dot.get_center()[0]), round(dot.get_center()[1])) not in current_guard_positions
                    and has_guard_neighbor((round(dot.get_center()[0]), round(dot.get_center()[1])))
                ]
            attacked_dot_idx = possible_attack_indices[0] if possible_attack_indices else 0
            attacked_dot = dots[attacked_dot_idx]
            attack_pos = (round(attacked_dot.get_center()[0]), round(attacked_dot.get_center()[1]))
        else:
            attacked_dot = dots[attacked_dot_idx]
        attacked_dots_indices.add(attacked_dot_idx)
        attacked_dot = dots[attacked_dot_idx]
        attack_pos = (round(attacked_dot.get_center()[0]), round(attacked_dot.get_center()[1]))

        slide_obj.play(attacked_dot.animate.set_color(RED).scale(1.8))
        slide_obj.wait(0.5)
        slide_obj.next_slide()

        neighbors = get_neighbors(attack_pos)
        dominating_guard_pos = next(n for n in neighbors if n in current_guard_positions)
        
        move_directions = get_move_direction(attack_pos, dominating_guard_pos, guard_coords, i)

        new_guard_coords = set()
        animations = []

        if isinstance(move_directions, dict):
            # Case 1: Hex grid, first attack (dictionary of moves)
            for (gx, gy) in guard_coords:
                dx, dy = move_directions.get((gx, gy), (0, 0))
                new_guard_coords.add((gx + dx, gy + dy))

        else:
            # Case 2: All other cases (uniform movement vector)
            dx, dy, _ = move_directions
            new_guard_coords = {(x + dx, y + dy) for x, y in guard_coords}

        guard_coords = new_guard_coords
        staying_guards, exiting_guards, entering_guards = partition_guards(guards, move_directions, guard_coords, dot_x_range, dot_y_range)

        if isinstance(move_directions, dict):
             if len(staying_guards) > 0:
                staying_anims = [g.animate.shift(np.array([move_directions.get((round(g.get_center()[0]), round(g.get_center()[1])), (0,0))[0], move_directions.get((round(g.get_center()[0]), round(g.get_center()[1])), (0,0))[1], 0])) for g in staying_guards]
                animations.append(AnimationGroup(*staying_anims))
             if len(exiting_guards) > 0:
                exiting_anims = [FadeOut(g, shift=np.array([move_directions.get((round(g.get_center()[0]), round(g.get_center()[1])), (0,0))[0], move_directions.get((round(g.get_center()[0]), round(g.get_center()[1])), (0,0))[1], 0])) for g in exiting_guards]
                animations.append(AnimationGroup(*exiting_anims))
        else: # Not a dict, uniform shift for all
            if len(staying_guards) > 0:
                animations.append(staying_guards.animate.shift(move_directions))
            if len(exiting_guards) > 0:
                animations.append(FadeOut(exiting_guards, shift=move_directions))

        if len(entering_guards) > 0:
            animations.append(FadeIn(entering_guards))
        animations.append(attacked_dot.animate.set_color(BLACK).scale(1/1.8))

        slide_obj.play(*animations, run_time=1.5)
        
        guards = VGroup(*staying_guards, *entering_guards)
        slide_obj.next_slide()

    fadeout_group = VGroup(bounding_rect, grid_lines, dots, guards)
    if coord_labels is not None:
        fadeout_group.add(coord_labels)
    slide_obj.play(FadeOut(fadeout_group))
    slide_obj.wait(0.5)

# --- Helper function to get pre-selected attack positions ---
def get_attack_positions(grid_type, dot_x_range, dot_y_range, num_attacks):
    """
    Returns pre-selected attack positions that demonstrate different movement directions
    while appearing somewhat random due to different locations.
    """
    positions = []
    
    if "Square Grid" in grid_type:
        # 4 attacks demonstrating 4 cardinal directions
        positions = [
            (-2, 1),   # Will trigger rightward movement
            (3, -1),   # Will trigger leftward movement
            (1, -2),   # Will trigger upward movement
            (-1, 2),   # Will trigger downward movement
        ]
    elif "Octagonal Grid" in grid_type:
        # 8 attacks demonstrating 8 directions (4 cardinal + 4 diagonal)
        positions = [
            (-3, 0),   # Right
            (3, 0),    # Left
            (0, -3),   # Up
            (0, 3),    # Down
            (-2, -2),  # Diagonal (up-right)
            (2, 2),    # Diagonal (down-left)
            (2, -2),   # Diagonal (up-left)
            (-2, 2),   # Diagonal (down-right)
        ]
    elif "Hexagonal Grid" in grid_type:
        # Single attack exactly as requested:
        # third row (y = 1), fifth column from the left (x = -2) in our integer grid.
        positions = [(-2, 1)]
    elif "Triangular Grid" in grid_type:
        # 6 attacks for triangular grid (6 directions)
        positions = [
            (-2, 0),   # Right
            (2, 0),    # Left
            (0, -2),   # Up
            (0, 2),    # Down
            (-1, -1),  # Diagonal 1
            (1, 1),    # Diagonal 2
        ]
    else:
        # Default fallback
        positions = [(-2, 1), (2, -1), (0, 2)]
    
    # Filter positions to ensure they're within the grid bounds
    valid_positions = []
    for x, y in positions[:num_attacks]:
        if x in dot_x_range and y in dot_y_range:
            valid_positions.append((x, y))
    
    # If we don't have enough valid positions, add some more from the center area
    while len(valid_positions) < num_attacks:
        for x in range(-3, 4):
            for y in range(-2, 3):
                if (x, y) not in valid_positions and x in dot_x_range and y in dot_y_range:
                    valid_positions.append((x, y))
                    if len(valid_positions) >= num_attacks:
                        break
            if len(valid_positions) >= num_attacks:
                break
    
    return valid_positions[:num_attacks]

# --- Main Scene Class ---
class GridDominationProofs(Slide):
    def construct(self):
        self.camera.background_color = WHITE
        
        # Different number of attacks for each grid type
        animate_grid_proof(self, "Square Grid", get_square_grid, get_square_guard_coords, get_square_neighbors, get_square_move_direction, num_attacks=4)
        animate_grid_proof(self, "Octagonal Grid", get_octagonal_grid, get_octagonal_guard_coords, get_octagonal_neighbors, get_square_move_direction, num_attacks=8)
        animate_grid_proof(self, "Hexagonal Grid", get_hexagonal_grid, get_hexagonal_guard_coords, get_hexagonal_neighbors, get_hexagonal_move_direction, num_attacks=1)
        animate_grid_proof(self, "Triangular Grid", get_triangular_grid, get_triangular_guard_coords, get_triangular_neighbors, get_square_move_direction, num_attacks=6)

