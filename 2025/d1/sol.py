def parse_input(file):
    """Parses new line-separated L$INT as negative, R$INT as positive."""
    with open(file, 'r') as f:
        lines = f.readlines()
    numbers = []
    for line in lines:
        if line.startswith('L'):
            numbers.append(-int(line[1:]))
        elif line.startswith('R'):
            numbers.append(int(line[1:]))
        else:
            raise ValueError(f"Invalid line: {line}")
    return numbers

def count_zero_hits(numbers, p2=False):
    """Counts how many times the cumulative sum hits zero, with a dial starting at 50, wrapping around at 0 and 100."""
    dial = 50
    zero_hits = 0
    for number in numbers:
        last_dial = dial
        dial = (dial + number) % 100
        if dial == 0:
            zero_hits += 1
        # count crossing zero if p2
        elif last_dial != 0:
            if dial < last_dial and p2 and number > 0:
                zero_hits += 1 + (number // 100)
            elif dial > last_dial and p2 and number < 0:
                zero_hits += 1 + (abs(number) // 100)
    return zero_hits

def part1(input_file):
    numbers = parse_input(input_file)
    result = count_zero_hits(numbers)
    return result

def part2(input_file):
    numbers = parse_input(input_file)
    result = count_zero_hits(numbers, p2=True)
    return result

# print(f"Part 1 example: {part1('example')}")
# print(f"Part 1: {part1('input')}")
# print(f"Part 2 example: {part2('example')}")
print(f"Part 2: {part2('input')}")
