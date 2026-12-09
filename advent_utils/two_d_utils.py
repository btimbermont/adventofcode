from dataclasses import dataclass
from typing import Tuple, Optional, List, Callable, Dict, Union


def read_file(path: str):
    with open(path, 'r') as file:
        return file.read()


Point = Tuple[int, int]
Route = List[Point]
infinity = 1000000000000000000000000000000000000000000000


def point_in_shape(shape_corners: List[Point], point: Point) -> bool:
    inside = False
    for i in range(len(shape_corners)):
        p1 = shape_corners[i - 1]
        p2 = shape_corners[i]

        # only check vertical edges
        if p1[0] == p2[0]:
            point_is_within_y_bounds = min(p1[1], p2[1]) <= point[1] <= max(p1[1], p2[1])
            if point[0] == p1[0] and point_is_within_y_bounds:
                return True  # point is on an edge = inside shape
            if point[0] < p1[0] and point_is_within_y_bounds:
                inside = not inside
        elif p1[1] == p2[1]:
            # horizontal edge: ignore, except if point is on it
            on_same_y = point[1] == p1[1]
            within_x_bounds = min(p1[0], p2[0]) <= point[0] <= max(p1[0], p2[0])
            if on_same_y and within_x_bounds:
                return True  # point is on an edge = inside shape
    return inside


class Rectangle:
    def __init__(self, point1: Point, point2: Point):
        self.original_points = [point1, point2]
        self.min_x, self.max_x = min(point1[0], point2[0]), max(point1[0], point2[0])
        self.min_y, self.max_y = min(point1[1], point2[1]), max(point1[1], point2[1])
        self.area = (self.max_x - self.min_x + 1) * (self.max_y - self.min_y + 1)
        self.shape = [(self.min_x, self.min_y),
                      (self.max_x, self.min_y),
                      (self.max_y, self.max_x),
                      (self.max_y, self.min_x)]

    def overlaps(self, other: 'Rectangle') -> bool:
        return not (other.max_x <= self.min_x or self.max_x <= other.min_x or
                    other.max_y <= self.min_y or self.max_y <= other.min_y)

    def __str__(self):
        return f'Rectangle({(self.min_x, self.min_y)},{(self.max_x, self.max_y)}, area = {self.area})'


def get_neighbors(point: Point, include_diagonals: bool = False) -> List[Point]:
    x, y = point
    up = x, y - 1
    right = x + 1, y
    down = x, y + 1
    left = x - 1, y
    neighbors = [up, right, down, left]
    if include_diagonals:
        tl = x - 1, y - 1
        tr = x + 1, y - 1
        bl = x - 1, y + 1
        br = x + 1, y + 1
        neighbors += [tl, tr, bl, br]
    return neighbors


def get_bounds(points: List[Point], padding: int = 1) -> Tuple[Point, Point]:
    min_x = min([x for x, y in points])
    max_x = max([x for x, y in points])
    min_y = min([y for x, y in points])
    max_y = max([y for x, y in points])
    return (min_x - 1, min_y - 1), (max_x + 1, max_y + 1)


def manhattan_dist(a: Point, b: Point) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


@dataclass
class Movement:
    direction: str
    name: str
    apply: Callable[[Point], Point]


MOVEMENTS = {
    '^': Movement('^', 'up', lambda p: (p[0], p[1] - 1)),
    '>': Movement('>', 'right', lambda p: (p[0] + 1, p[1])),
    'v': Movement('v', 'down', lambda p: (p[0], p[1] + 1)),
    '<': Movement('<', 'left', lambda p: (p[0] - 1, p[1]))
}
directions = '^>v<'


def turn_right(movement: Movement) -> Movement:
    i = directions.index(movement.direction)
    return MOVEMENTS[directions[(i + 1) % 4]]


def turn_left(movement: Movement) -> Movement:
    i = directions.index(movement.direction)
    return MOVEMENTS[directions[(i - 1) % 4]]


class String2dMap:
    def __init__(self, path: str = None, input: str = None, wall_characters: str = '#'):
        if not (path or input):
            raise ValueError("Map needs some input!")
        if not input:
            input = read_file(path)
        self.map = [[c for c in line] for line in input.splitlines()]
        self.max_y = len(self.map)
        self.max_x = len(self.map[0])
        self.lookup = dict()
        self.wall_characters = wall_characters
        for y, line in enumerate(self.map):
            for x, content in enumerate(line):
                points = self.lookup.get(content, set())
                points.add((x, y))
                self.lookup[content] = points

    def copy(self):
        return String2dMap(input=str(self), wall_characters=self.wall_characters)

    def get_cell(self, point: Point) -> Optional[str]:
        x, y = point
        if y < 0 or y >= len(self.map) or x < 0 or x >= len(self.map[y]):
            return None
        return self.map[y][x]

    def set_cell(self, point: Point, new_content: str):
        old_cell = self.get_cell(point)
        if not old_cell:
            return
        x, y = point
        self.map[y][x] = new_content
        self.lookup[old_cell].remove(point)
        points = self.lookup.get(new_content, set())
        points.add(point)
        self.lookup[new_content] = points

    def lookup_content(self, cell: str) -> List[Point]:
        return list(self.lookup[cell])

    def get_neighbors(self, point: Point, filter_outside: bool = True, include_diagonals: bool = False) -> List[Point]:
        neighbors = [(x, y) for x, y in get_neighbors(point, include_diagonals) if
                     not filter_outside or (0 <= y < self.max_y and 0 <= x < self.max_x)]
        return neighbors

    def set_wall(self, wall_characters: str):
        self.wall_characters = wall_characters

    def is_wall(self, point: Point):
        return self.get_cell(point) and self.get_cell(point) in self.wall_characters

    def _get_shortest_distance_map(self, start: Point, end: Point) -> Dict[Point, int]:
        shortest_distance_map = {start: 0}
        added_points = {start}
        distance = 0
        while added_points:
            next_points = {neighbor for point in added_points for neighbor in get_neighbors(point)
                           if neighbor not in shortest_distance_map.keys()
                           and 0 <= neighbor[0] < self.max_x
                           and 0 <= neighbor[1] < self.max_y
                           and not self.is_wall(neighbor)}
            next_points = list(next_points)
            distance += 1
            for p in next_points:
                shortest_distance_map[p] = distance
                if p == end:
                    break
            added_points = next_points
        return shortest_distance_map

    def get_shortest_distance(self, start: Point, end: Point) -> Optional[int]:
        return self._get_shortest_distance_map(start, end).get(end, None)

    def get_shortest_routes(self, start: Point, end: Point) -> List[Route]:
        distance_map = self._get_shortest_distance_map(start, end)
        routes = [[end]]
        current_distance = distance_map.get(end)
        while current_distance > 0:
            current_distance -= 1
            new_routes = []
            for r in routes:
                next_points = [p for p in get_neighbors(r[0])
                               if not self.is_wall(p)
                               and distance_map[p] == current_distance]
                new_routes = new_routes + [[p] + r for p in next_points]
            routes = new_routes
        return routes

    def all_points(self) -> List[Point]:
        return [(x, y) for y in range(self.max_y) for x in range(self.max_x)]

    def __str__(self):
        return "\n".join(["".join(line) for line in self.map])

    def print_route(self, route: Route) -> str:
        return self.print_with_override({p: 'O' for p in route})

    def print_with_override(self, overrides: Dict[Point, str]):
        output = [[cell for cell in line] for line in str(self).splitlines()]
        for p, v in overrides.items():
            x, y = p
            output[y][x] = v
        return "\n".join(["".join(line) for line in output])


class SparsePointMap(String2dMap):
    def __init__(self, points: Dict[Point, str], empty_cell: str = '.'):
        top_left, bottom_right = get_bounds(list(points.keys()))
        min_x, min_y = top_left
        max_x, max_y = bottom_right
        lines = ''
        for y in range(min_y, max_y + 1):
            for x in range(min_x, max_x + 1):
                lines += points.get((x, y), empty_cell)
            lines += '\n'
        wall_chars = ''.join(set(points.values()))
        super().__init__(input=lines, wall_characters=wall_chars)


class Vector(Tuple[int, int]):
    def __new__(cls, x: Union[int, Tuple[int, int]], y: int = None):
        return tuple.__new__(Vector, (x, y)) if isinstance(x, int) else tuple.__new__(Vector, x)

    @property
    def x(self):
        return self[0]

    @property
    def y(self):
        return self[1]

    def __add__(self, other):
        if not isinstance(other, Tuple):
            raise ValueError("cannot add vector to something that isn't another vector or tuple")
        return Vector(self.x + other[0], self.y + other[1])

    def __sub__(self, other):
        if not isinstance(other, Tuple):
            raise ValueError("cannot add vector to something that isn't another vector or tuple")
        return Vector(self.x - other[0], self.y - other[1])

    def scale(self, scale: float) -> 'Vector':
        return Vector(int(scale * self.x), int(scale * self.y))

    def rotate_right(self) -> 'Vector':
        return Vector(-self.y, self.x)

    def inverse(self) -> 'Vector':
        return Vector(-self.x, -self.y)


def diff(x: Point, y: Point) -> Vector:
    return Vector(y[0] - x[0], y[1] - x[1])


def rotate_clockwise(matrix):
    return [list(row) for row in zip(*matrix[::-1])]
