def parse_input(file):
    """Parses grid into dict of complex coordinates and values"""
    with open(file) as f:
        grid = {}
        for y, line in enumerate(f):
            for x, char in enumerate(line.strip()):
                grid[complex(x, y)] = char
    return grid

def find_squares(grid):
    # set of '#' coordinates
    trees = {coord for coord, value in grid.items() if value == '#'}
    print(f"Found {len(trees)} '#' points in the grid.")

    # start at max i and j
    max_x = int(max(coord.real for coord in trees))
    max_y = int(max(coord.imag for coord in trees))
    print(f"Grid dimensions: max_x={max_x}, max_y={max_y}")
    squares = set()

    for size in range(1, min(max_x, max_y) + 1):
        for x in range(max_x - size + 1):
            for y in range(max_y - size + 1):
                square_coords = {
                    complex(x, y),
                    complex(x + size, y),
                    complex(x, y + size),
                    complex(x + size, y + size)
                }
                if square_coords.issubset(trees):
                    print(f"Found square at top-left ({x}, {y}) with size {size}.")
                    squares.add((x, y, size))

    return squares

def in_bounds(pt, max_x, max_y):
    return 0 <= pt.real <= max_x and 0 <= pt.imag <= max_y

def find_squares_dia(grid):
    trees = {coord for coord, value in grid.items() if value == "#"}
    print(f"Found {len(trees)} '#' points in the grid.")

    if len(trees) < 4:
        return set()

    max_x = int(max(coord.real for coord in trees))
    max_y = int(max(coord.imag for coord in trees))
    print(f"Grid dimensions: max_x={max_x}, max_y={max_y}")

    tree_list = list(trees)
    squares = set()

    for i, a in enumerate(tree_list):
        for b in tree_list[i + 1 :]:
            v = b - a
            for rot in (1j, -1j):
                perp = v * rot
                c = a + perp
                d = b + perp

                if not (in_bounds(c, max_x, max_y) and in_bounds(d, max_x, max_y)):
                    continue

                if c in trees and d in trees:
                    print(f"Found square with corners: {a}, {b}, {c}, {d}")
                    squares.add(frozenset((a, b, c, d)))

    return squares

def part1(input_file):
    grid = parse_input(input_file)
    return len(find_squares(grid))

def part2(input_file):
    grid = parse_input(input_file)
    return len(find_squares_dia(grid))

print(part1("input"))
print(part2("input"))
