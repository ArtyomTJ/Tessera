"""Check the numerical examples in docs/h3-weak-periodic.md."""

from math import dist, sqrt


def geometry(vertices):
    successors = vertices[1:] + vertices[:1]
    area = sum(x * next_y - y * next_x for (x, y), (next_x, next_y) in
               zip(vertices, successors)) / 2
    lengths = [dist(start, end) for start, end in zip(vertices, successors)]
    return area, sum(lengths), lengths


def pentagons():
    # Directions 0, pi/3, and 2*pi/3, with epsilon = 0.01.
    height = sqrt(3) / 2
    u = complex(1, 0)
    v = 1.01 * complex(0.5, height)
    w = 1.02 * complex(-0.5, height)
    center = (u + v + w) / 2
    hexagon = [point - center for point in (0, u, u + v, u + v + w, v + w, w)]
    offsets = (-0.018814834894451623, -0.018530421251561152, 0)
    junction = complex(0.005777493623012664, 0.009109115947199776)
    cuts = []
    for index, offset in zip((0, 2, 4), offsets):
        start, end = hexagon[index:index + 2]
        edge = end - start
        cuts.append((start + end) / 2 + offset * edge / abs(edge))

    return [[(point.real, point.imag) for point in (
        junction, cuts[i], hexagon[2 * i + 1], hexagon[(2 * i + 2) % 6],
        cuts[(i + 1) % 3],
    )] for i in range(3)]


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    tolerance = 1e-12
    triangles = [
        [(0, 0), (1, 0), (0.5 + 5 / (2 * sqrt(3)), 2)],
        [(0, 0), (2, 0), (1 + 2 * sqrt(2 / 3), 1)],
    ]
    for triangle in triangles:
        area, perimeter, _ = geometry(triangle)
        check(abs(area - 1) < tolerance, "Expected triangle area 1")
        check(abs(perimeter - 6) < tolerance, "Expected triangle perimeter 6")
    check(all(abs(length - 1) > tolerance for length in geometry(triangles[1])[2]),
          "The second triangle should have no side of length 1")
    print("Triangles: area 1, perimeter 6, two distinct shapes")

    areas, perimeters, longest_sides = [], [], []
    for polygon in pentagons():
        for i, (x, y) in enumerate(polygon):
            ax, ay = polygon[(i + 1) % 5]
            bx, by = polygon[(i + 2) % 5]
            cross = (ax - x) * (by - ay) - (ay - y) * (bx - ax)
            check(cross > 0, "Expected a positive turn at each pentagon vertex")
        area, perimeter, lengths = geometry(polygon)
        areas.append(area)
        perimeters.append(perimeter)
        longest_sides.append(max(lengths))
    check(max(areas) - min(areas) < tolerance, "Pentagon areas differ")
    check(max(perimeters) - min(perimeters) < tolerance, "Pentagon perimeters differ")
    check(all(abs(actual - expected) < tolerance for actual, expected in
              zip(sorted(longest_sides), (1, 1.01, 1.02))), "Unexpected longest sides")
    print(f"Pentagons: area {areas[0]:.9f}, perimeter {perimeters[0]:.9f}")
    print("Longest sides:", ", ".join(f"{side:.2f}" for side in sorted(longest_sides)))


if __name__ == "__main__":
    main()
