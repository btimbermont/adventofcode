from typing import Tuple, List

from advent_utils.two_d_utils import String2dMap, Point

based_durations = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}


def fill_in_damaged_traces(map: String2dMap) -> List[Tuple[Point, str]]:
    damaged_traces = map.lookup_content('.')
    filled_in = []
    for damaged_trace in damaged_traces:
        possibilities = get_possible_content(map, damaged_trace)
        if len(possibilities) == 1:
            map.set_cell(damaged_trace, possibilities[0])
            filled_in.append((damaged_trace, possibilities[0]))
    return filled_in

def fill_in_loop(map: String2dMap) -> List[Tuple[Point, str]]:
    filled_in = fill_in_damaged_traces(map)
    all_actions = [] + filled_in
    while filled_in:
        filled_in = fill_in_damaged_traces(map)
        all_actions += filled_in
    return all_actions

def get_possible_content(map: String2dMap, p: Point) -> List[str]:
    top = map.get_cell((p[0], p[1] - 1))
    top_possible = top is not None and top in '.|F7'
    top_required = top_possible and top != '.'

    bottom = map.get_cell((p[0], p[1] + 1))
    bottom_possible = bottom is not None and bottom in '.|LJ'
    bottom_required = bottom_possible and bottom != '.'

    left = map.get_cell((p[0] - 1, p[1]))
    left_possible = left is not None and left in '.-LF'
    left_required = left_possible and left != '.'

    right = map.get_cell((p[0] + 1, p[1]))
    right_possible = right is not None and right in '.-7J'
    right_required = right_possible and right != '.'

    # add possibilities
    possibilities = []
    if top_possible and bottom_possible:
        possibilities.append('|')
    if left_possible and right_possible:
        possibilities.append('-')
    if top_possible and left_possible:
        possibilities.append('J')
    if top_possible and right_possible:
        possibilities.append('L')
    if bottom_possible and left_possible:
        possibilities.append('7')
    if bottom_possible and right_possible:
        possibilities.append('F')
    # remove based on requirements
    if top_required:
        rem(possibilities, '-')
        rem(possibilities, '7')
        rem(possibilities, 'F')
    if bottom_required:
        rem(possibilities, '-')
        rem(possibilities, 'J')
        rem(possibilities, 'L')
    if left_required:
        rem(possibilities, '|')
        rem(possibilities, 'L')
        rem(possibilities, 'F')
    if right_required:
        rem(possibilities, '|')
        rem(possibilities, 'J')
        rem(possibilities, '7')
    return possibilities


def rem(list, element):
    if element in list:
        list.remove(element)


def print_time(pos: Point, trace: str) -> int:
    base_time = based_durations[trace]
    position_factor = 1 + pos[1] + 1000 * pos[0]
    return base_time * position_factor

def total_print_time(map: String2dMap) -> int:
    total_time = 0
    for point in map.all_points():
        trace = map.get_cell(point)
        if trace in based_durations.keys():
            total_time += print_time(point, trace)
    return total_time

def try_complete(map: String2dMap) -> bool:
    damaged_traces = map.lookup_content('.')
    if not damaged_traces:
        return True
    point = damaged_traces[0]
    options = get_possible_content(map, point)
    for option in options:
        print(f'Trying {option} at {point}')
        all_actions = [map.set_cell(point, option)]
        fill_in_loop(map)

if __name__ == '__main__':
    map = String2dMap(path='test_input.txt')
    print('part 1')
    print(map)
    actions = fill_in_loop(map)
    print(f'Filled in {len(actions)} traces')
    print(map)
    print(f'total time: {total_print_time(map)}')

    print('part2')
