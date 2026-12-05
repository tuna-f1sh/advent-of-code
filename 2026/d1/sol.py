import itertools
from collections import Counter

def parse_input(file):
    """Parses new line-separated numbers"""
    with open(file, 'r') as f:
        lines = f.readlines()
    numbers = []
    for line in lines:
        line = line.strip()
        if line:
            numbers.append(int(line))
    return numbers

def find_most_common_three(numbers):
    """Finds the three most common numbers in a list"""
    counter = Counter(numbers)
    most_common = counter.most_common(3)
    res = 1
    for num, count in most_common:
        res *= num
    return res

def part1(input_file):
    numbers = parse_input(input_file)
    result = find_most_common_three(numbers)
    return result

def part2(input_file):
    numbers = parse_input(input_file)
    return result

print(f"Part 1 example: {part1('example')}")
print(f"Part 1: {part1('input')}")
# print(f"Part 2 example: {part2('example')}")
# print(f"Part 2: {part2('input')}")
