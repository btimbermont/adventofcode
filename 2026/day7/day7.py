from typing import Dict

from advent_utils.two_d_utils import Vector


def get_location(locations:Dict[str, str], location:str) -> Vector:
    words = locations[location].split()
    if words[2] == 'at':
        x,y = words[3].split(',')
        return Vector(int(x), int(y))
    # recursive lookups
    if words[-2] == 'from':
        offset = words[2].split(',')
        offset = Vector(int(offset[0]), int(offset[1]))
        anchor = get_location(locations, words[-1])
        return anchor + offset
    if words[2] == 'between':
        point_a = words[-3]
        point_a =get_location(locations, point_a)
        point_b = words[-1]
        point_b =get_location(locations, point_b)
        return (point_a + point_b).scale(0.5)

if __name__ == '__main__':
    with open('input.txt') as f:
        lines = [l.strip() for l in f.readlines()]
    lines = {l.split()[0]: l for l in lines}
    print('part 1')
    print(get_location(lines, 'SHOVEL'))
