from typing import Dict, List, Optional

from advent_utils.two_d_utils import Vector

cached_locations: Dict[str, Vector] = {}


def get_location(locations: Dict[str, List[str]], location: str, unknowns:List[str] = None) -> Optional[Vector]:
    if unknowns is None:
        unknowns = []
    if location in cached_locations:
        return cached_locations[location]
    if location in unknowns:
        return None
    rules = locations[location]
    for rule in rules:
        value = evaluate_rule(rule, locations, unknowns)
        if value:
            return value
    return None


def evaluate_rule(rule: str, locations: Dict[str, List[str]], unknowns: List[str]) -> Optional[Vector]:
    words = rule.split()
    if not words:
        raise ValueError(f'Unknown location: {location}')
    if words[2] == 'at':
        x, y = words[3].split(',')
        vector = Vector(int(x), int(y))
        cached_locations[words[0]] = vector
        return vector
    # recursive lookups
    unknowns.append(words[0])
    if words[-2] == 'from':
        offset = words[2].split(',')
        offset = Vector(int(offset[0]), int(offset[1]))
        anchor = get_location(locations, words[-1], unknowns)
        if anchor:
            vector = anchor + offset
            cached_locations[words[0]] = vector
            unknowns.remove(words[0])
            return vector
    if words[2] == 'between':
        point_a = words[-3]
        point_a = get_location(locations, point_a, unknowns)
        point_b = words[-1]
        point_b = get_location(locations, point_b, unknowns)
        if point_a and point_b:
            vector = (point_a + point_b).scale(0.5)
            cached_locations[words[0]] = vector
            unknowns.remove(words[0])
            return vector
    if words[-2] == 'minus':
        point_b = words[-3]
        point_b = get_location(locations, point_b, unknowns)
        point_c = words[-1]
        point_c = get_location(locations, point_c, unknowns)
        if point_b and point_c:
            vector = point_b.scale(2) - point_c
            cached_locations[words[0]] = vector
            unknowns.remove(words[0])
            return vector
    return None


def expand_rules(locations: Dict[str, List[str]]) -> Dict[str, List[str]]:
    new_rules = []
    for location, rules in locations.items():
        for rule in rules:
            words = rule.split()
            # reverse anchor rule
            if words[-2] == 'from':
                offset = words[2].split(',')
                offset = Vector(int(offset[0]), int(offset[1]))
                offset = offset.inverse()
                new_rules.append(f'{words[-1]} is {offset[0]},{offset[1]} from {words[0]}')
            if words[2] == 'between':
                point_a = words[-3]
                point_b = words[0]
                point_c = words[-1]
                new_rules.append(f'{point_a} is located at 2x {point_b} minus {point_c}')
                new_rules.append(f'{point_c} is located at 2x {point_b} minus {point_a}')
    for rule in new_rules:
        point = rule.split()[0]
        if point not in locations.keys():
            locations[point] = [rule]
        else:
            locations[point].append(rule)


def is_x(top_left: Vector, size: int) -> bool:
    for i in range(size):
        if Vector(top_left[0] + i, top_left[1] + i) not in cached_locations.values():
            return False
        if Vector(top_left[0] + i, top_left[1] + size - 1 - i) not in cached_locations.values():
            return False
    return True


def get_size_of_X(top_left: Vector) -> int:
    max_size = 0
    for size in range(2, 100):
        if is_x(top_left, size):
            max_size = size
    return max_size


if __name__ == '__main__':
    with open('input.txt') as f:
        lines = [l.strip() for l in f.readlines()]
    lines = {l.split()[0]: [l] for l in lines}
    expand_rules(lines)
    print('part 1')
    print(get_location(lines, 'SHOVEL'))
    print('part 2')
    # get all points in cached_locations
    print(f'Calculating {len(lines) - len(cached_locations)} locations')
    did_something = True
    while did_something:
        print(f'cached locations: {len(cached_locations)}')
        did_something = False
        for point in lines.keys():
            if point not in cached_locations.keys():
                result = get_location(lines, point)
                if result:
                    did_something = True
        print(f'cached locations: {len(cached_locations)}')

    print(f'calculated all possible locations, {len(lines) - len(cached_locations)} locations cannot be located')
    # locate a giant X
    locations = cached_locations.values()
    # TODO: detect diagonals that have lots of points on them?
    # TODO!!! 400+ points not found because inverse logic should be used! implement this!
    for location in locations:
        # check how many points are on either diagonal
        downward_count = 0
        downward_diagonal = [location]
        upward_count = 0
        upward_diagonal = [location]
        for other_location in locations:
            if location == other_location:
                continue
            diff = other_location - location
            if diff[0] == diff[1]:
                downward_count += 1
                downward_diagonal.append(other_location)
            if diff[0] == -diff[1]:
                upward_count += 1
                upward_diagonal.append(other_location)
        if upward_count:
            print(f'upward diagnoal: {upward_diagonal}')
        if downward_count:
            print(f'downward diagnoal: {downward_diagonal}')
