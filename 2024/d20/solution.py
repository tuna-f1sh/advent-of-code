import heapq
from typing import Dict, Tuple

def parse_input(f: str) -> Tuple[Dict[Tuple[int, int], str], Tuple[int, int], Tuple[int, int]]:
    track = {}
    start = None
    end = None
    with open(f) as file:
        for x, row in enumerate(file):
            for y, cell in enumerate(row.strip()):
                if cell == 'S':
                    start = (x, y)
                    track[(x, y)] = '.'
                elif cell == 'E':
                    end = (x, y)
                    track[(x, y)] = '.'
                else:
                    track[(x, y)] = cell

    if start is None or end is None:
        raise ValueError("No start or end")

    return track, start, end

def find_cost(track, start, end):
    open_set = []
    heapq.heappush(open_set, (0, start, [start]))  # (g_score, position, path)

    g_score = {start: 0}

    while open_set:
        p, current_pos, path = heapq.heappop(open_set)

        if current_pos == end:
            # return flat cost and path to search again for cheats
            print(f"cost: {p}")
            return p, path

        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            neighbor = (current_pos[0] + dx, current_pos[1] + dy)
            if neighbor not in track or track[neighbor] == '#':
                continue

            tentative_g_score = p + 1

            if tentative_g_score < g_score.get(neighbor, float('inf')):
                g_score[neighbor] = tentative_g_score
                heapq.heappush(open_set, (tentative_g_score, neighbor, path + [neighbor]))

    return None

def find_cheats(track, path):
    
