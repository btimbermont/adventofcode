from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class Light:
    id: int
    connected_lights: List[int] = field(default_factory=list)

    def connect_light(self, other_light: int):
        if other_light not in self.connected_lights:
            self.connected_lights.append(other_light)

    def is_corner(self) -> bool:
        return len(self.connected_lights) == 2

    def is_border(self) -> bool:
        return len(self.connected_lights) <= 3

    def is_middle(self) -> bool:
        return len(self.connected_lights) == 4


def untangle(lights: Dict[int, Light]) -> List[List[Light]]:
    grid = []
    already_mapped = []
    # first construct the first row, start with random corner
    first_row = [[l for l in lights.values() if l.is_corner()][0]]
    already_mapped.append(first_row[0].id)
    while True:
        next_element = [lights[l] for l in first_row[-1].connected_lights if
                        lights[l].is_border() and l not in already_mapped][0]
        first_row.append(next_element)
        already_mapped.append(next_element.id)
        if next_element.is_corner():
            break
    grid.append(first_row)
    # next rows
    while True:
        last_row = grid[-1]
        next_row = [lights[id] for id in last_row[0].connected_lights if id not in already_mapped]
        if len(next_row) == 0:
            break
        already_mapped.append(next_row[0].id)
        left_element = next_row[0]
        for top_element in last_row[1:]:
            top_neighbors = [id for id in top_element.connected_lights if id not in already_mapped]
            left_neighbors = [id for id in left_element.connected_lights if id not in already_mapped]
            next_element = set(top_neighbors).intersection(set(left_neighbors))
            if len(next_element) != 1:
                raise ValueError(f'expected just one element? got {next_element}')
            next_element = lights[list(next_element)[0]]
            next_row.append(next_element)
            left_element = next_element
            already_mapped.append(next_element.id)
            if next_element.is_corner():
                break
        grid.append(next_row)

    return grid


if __name__ == '__main__':
    lights: Dict[int, Light] = dict()


    def get_or_create_light(id: int) -> Light:
        if id not in lights:
            lights[id] = Light(id)
        return lights[id]


    with open('input.txt') as f:
        for line in f.readlines():
            line = line.strip()
            id, connected_lights = line.split('-')
            light = get_or_create_light(int(id))
            for connected_id in connected_lights.split(','):
                connected_light = get_or_create_light(int(connected_id))
                light.connect_light(connected_light.id)
                connected_light.connect_light(light.id)
    print('part 1')
    grid = untangle(lights)
    for row in grid:
        print(' '.join([str(l.id) for l in row]))
    size = len(grid)
    middle = grid[size//2][size//2]
    print(f'Middel: {middle}')
