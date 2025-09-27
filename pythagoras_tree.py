from __future__ import annotations
import argparse
import math
import turtle


def draw_square(t: turtle.Turtle, x: float, y: float, size: float, angle_degrees: float, fill_color: str | None = None) -> None:
    """
    Draw a filled (or unfilled) square whose bottom-left corner is (x, y),
    with side length `size`, rotated by `angle_degrees` (0 means pointing to the right).

    The turtle is not assumed to start at any particular position or heading.
    """
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()

    t.penup()
    t.goto(x, y)
    t.setheading(angle_degrees)
    t.pendown()

    for _ in range(4):
        t.forward(size)
        t.left(90)

    if fill_color:
        t.end_fill()


def interpolate_color(level: int, max_level: int) -> str:
    """
    Create a simple gradient from brown-ish trunk to green-ish leaves.
    Returns a color string acceptable by turtle (e.g., "#rrggbb").
    """
    if max_level <= 0:
        return "#228B22"

    start = (139, 69, 19)
    end   = (34, 139, 34)

    t = level / max_level
    r = int(start[0] + (end[0] - start[0]) * t)
    g = int(start[1] + (end[1] - start[1]) * t)
    b = int(start[2] + (end[2] - start[2]) * t)
    return f"#{r:02x}{g:02x}{b:02x}"


def draw_pythagoras_tree(
    t: turtle.Turtle,
    bottom_left_x: float,
    bottom_left_y: float,
    size: float,
    base_angle_degrees: float,
    level: int,
    max_level: int,
) -> None:
    """
    Recursively draw a Pythagoras Tree.

    Geometry used (classic symmetric version):
        - Each node is a square.
        - Two child squares are placed on the top side of the parent square.
        - Split angle is 45° for both children (one rotated +45°, one -45°).
        - Each child square has side length = parent_size / sqrt(2).
        - The right child's bottom-left is shifted by (parent_size / 2) along the top side.

    Arguments:
        t: turtle.Turtle used for drawing.
        bottom_left_x, bottom_left_y: bottom-left corner of the current square.
        size: side length of the current square.
        base_angle_degrees: rotation of the current square (0 = to the right).
        level: current recursion level (0 means draw only this square).
        max_level: maximum recursion level chosen by the user (for coloring).
    """
    color = interpolate_color(max_level - level, max_level)
    draw_square(t, bottom_left_x, bottom_left_y, size, base_angle_degrees, fill_color=color)

    if level == 0:
        return

    angle_radians = math.radians(base_angle_degrees)

    ux = (math.cos(angle_radians), math.sin(angle_radians))
    uy = (-math.sin(angle_radians), math.cos(angle_radians))

    top_left_x = bottom_left_x + size * uy[0]
    top_left_y = bottom_left_y + size * uy[1]

    child_size = size / math.sqrt(2)
    left_child_angle = base_angle_degrees + 45.0
    right_child_angle = base_angle_degrees - 45.0

    left_child_bl_x = top_left_x
    left_child_bl_y = top_left_y

    right_child_bl_x = top_left_x + (size / 2.0) * ux[0]
    right_child_bl_y = top_left_y + (size / 2.0) * ux[1]

    draw_pythagoras_tree(
        t,
        left_child_bl_x,
        left_child_bl_y,
        child_size,
        left_child_angle,
        level - 1,
        max_level,
    )
    draw_pythagoras_tree(
        t,
        right_child_bl_x,
        right_child_bl_y,
        child_size,
        right_child_angle,
        level - 1,
        max_level,
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Draw a Pythagoras Tree fractal using recursion (turtle graphics)."
    )
    parser.add_argument(
        "--level",
        type=int,
        default=9,
        help="Recursion depth (e.g., 6..12). Higher values draw more detail (default: 9).",
    )
    parser.add_argument(
        "--size",
        type=float,
        default=120.0,
        help="Base square size in pixels (default: 120).",
    )
    parser.add_argument(
        "--angle",
        type=float,
        default=0.0,
        help="Base rotation angle of the trunk square in degrees (default: 0).",
    )
    args = parser.parse_args()

    screen = turtle.Screen()
    screen.title("Pythagoras Tree (Recursive Fractal)")
    screen.bgcolor("white")

    pen = turtle.Turtle(visible=False)
    pen.speed(0)
    pen.penup()
    turtle.tracer(False)

    base_x = -args.size / 2.0
    base_y = -screen.window_height() * 0.35

    draw_pythagoras_tree(
        pen,
        base_x,
        base_y,
        args.size,
        args.angle,
        level=args.level,
        max_level=args.level,
    )

    turtle.tracer(True)
    pen.hideturtle()
    turtle.done()


if __name__ == "__main__":
    main()
