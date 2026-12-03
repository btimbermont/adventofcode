from advent_utils.two_d_utils import String2dMap, Point, Vector


def is_square(map: String2dMap, top_left: Point, size: int) -> bool:
    if size < 1 or top_left[0] + size >= map.max_x or top_left[1] + size >= map.max_y:
        return False
    x_min, x_max = top_left[0], top_left[0] + size
    y_min, y_max = top_left[1], top_left[1] + size
    top_right = (x_max, y_min)
    bottom_left = (x_min, y_max)
    bottom_right = (x_max, y_max)
    return map.is_wall(top_left) and map.is_wall(top_right) and map.is_wall(bottom_left) and map.is_wall(bottom_right)


def is_skewed_square(map: String2dMap, top_left: Point) -> int:
    top_right_candidates = [tree for tree in map.lookup_content('#') if
                            tree[0] > top_left[0] and tree[1] >= top_left[1]]
    possible_vectors = [Vector(tree[0] - top_left[0], tree[1] - top_left[1]) for tree in top_right_candidates]
    squares = 0
    for vector in possible_vectors:
        top_right = vector + top_left
        bottom_left = vector.rotate_right() + top_left
        bottom_right = vector.rotate_right() + top_right
        if map.is_wall(top_left) and map.is_wall(top_right) and map.is_wall(bottom_left) and map.is_wall(bottom_right):
            squares += 1
    return squares


if __name__ == '__main__':
    map = String2dMap(path='./input.txt')
    print('part 1')
    squares = 0
    for tree in map.lookup_content('#'):
        for size in range(max(map.max_x - tree[0], map.max_y - tree[1])):
            if is_square(map, tree, size):
                squares += 1
    print(squares)

    print('part 2')
    squares = 0
    print(map)
    for tree in map.lookup_content('#'):
        squares += is_skewed_square(map, tree)
    print(squares)
