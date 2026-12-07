from typing import Dict

from advent_utils.two_d_utils import Vector

cached_locations: Dict[str, Vector] = {}


def get_location(locations: Dict[str, str], location: str) -> Vector:
    if location in cached_locations:
        return cached_locations[location]
    words = locations[location].split()
    if not words:
        raise ValueError(f'Unknown location: {location}')
    if words[2] == 'at':
        x, y = words[3].split(',')
        vector = Vector(int(x), int(y))
        cached_locations[location] = vector
        return vector
    # recursive lookups
    if words[-2] == 'from':
        offset = words[2].split(',')
        offset = Vector(int(offset[0]), int(offset[1]))
        anchor = get_location(locations, words[-1])
        vector = anchor + offset
        cached_locations[location] = vector
        return vector
    if words[2] == 'between':
        point_a = words[-3]
        point_a = get_location(locations, point_a)
        point_b = words[-1]
        point_b = get_location(locations, point_b)
        vector = (point_a + point_b).scale(0.5)
        cached_locations[location] = vector
        return vector
    raise ValueError(f'Unknown format: {locations[location]}')


def is_x(top_left: Vector, size: int) -> bool:
    for i in range(size):
        if Vector(top_left[0] + i, top_left[1] + i) not in cached_locations.values():
            return False
        if Vector(top_left[0] + i, top_left[1] + size - i) not in cached_locations.values():
            return False
    return True

def get_size_of_X(top_left:Vector) -> int:
    max_size = 0
    for size in range(1, 20):
        if is_x(top_left, size):
            max_size = size
        else:
            break
    return max_size


if __name__ == '__main__':
    with open('input.txt') as f:
        lines = [l.strip() for l in f.readlines()]
    lines = {l.split()[0]: l for l in lines}
    print('part 1')
    print(get_location(lines, 'SHOVEL'))
    print('part 2')
    # get all points in cached_locations
    print(f'Calculating {len(lines) - len(cached_locations)} locations')
    for point in lines.keys():
        if point not in cached_locations.keys():
            try:
                get_location(lines, point)
            except KeyError:
                pass
    print(f'calculated all possible locations, {len(lines) - len(cached_locations)} locations cannot be located')
    # locate a giant X
    locations = cached_locations.values()
    for l in locations:
        size = get_size_of_X(l)
        if size:
            print(f'size of X at {l}: {size}')
