ORDER = 'roygbv'

def parse_input(file):
    """Parses new path as string in file"""
    with open(file, 'r') as f:
        lines = f.readlines()
    return lines[0].strip()

def count_moves_to_chars(path):
    pos = ORDER[0]
    count = 0
    for c in path:
        if c == pos:
            # need to move once
            pos = ORDER[(count + 1) % len(ORDER)]
        while c != pos:
            count += 1
            pos = ORDER[count % len(ORDER)]
    return count

def rearrange_path_furthest_distance(path):
    """Rearranges path to maximize distance travelled

    The path must start with 'r'

    So weight towards repeat characters and moving blocks so distance is maximized. Eg 'r' to 'v' is 5 moves, 'r' to 'o' is 1 move. So we want to move from 'r' to 'v' as much as possible. This means we want to group the same characters together and then order them in a way that maximizes the distance between them.
    """

def part1(input_file):
    instr = parse_input(input_file)
    result = count_moves_to_chars(instr)
    return result

def part2(input_file):
    instr = parse_input(input_file)
    # instr = 'rybryb'
    path = rearrange_path_furthest_distance(instr)
    print(f"Rearranged path: {path}")
    result = count_moves_to_chars(path)
    return result

print(f"Part 1 example: {part1('example')}")
print(f"Part 1: {part1('input')}")
print(f"Part 2 example: {part2('example')}")
print(f"Part 2: {part2('input')}")
