import math

from advent_utils.two_d_utils import String2dMap

if __name__ == '__main__':
    with open('test_input.txt') as f:
        full_map = f.read()
    regions = full_map.split('\n\n')
    print('part 1')
    region_results = []
    for region_count, region in enumerate(regions):
        print(f'Region {region_count}:\n{region}')
        region = String2dMap(input=region)
        robots = region.lookup_content('@')
        shelters = region.lookup_content('S')
        instructions_needed = []
        for robot in robots:
            for shelter in shelters:
                distance = region.get_shortest_distance(robot, shelter)
                if distance is not None:
                    print(f'Robot {robot} to shelter {shelter}: {distance}')
                    instructions_needed.append(distance)
        if len(instructions_needed) != len(robots):
            raise ValueError(f'Got {len(robots)} robots but only {len(instructions_needed)} results')
        region_results.append(sum(instructions_needed))
    print(f'Region results: {region_results}, total: {math.prod(region_results)}')

    print('part 2')
    region_results = []
    for region_count, region in enumerate(regions):
        print(f'Region {region_count}:\n{region}')
        region = String2dMap(input=region)
        robots = region.lookup_content('@')
        shelters = region.lookup_content('S')
        paths = []
        for robot in robots:
            for shelter in shelters:
                distance = region.get_shortest_distance(robot, shelter)
                if distance is not None:
                    print(f'Robot {robot} to shelter {shelter}: {distance}')
                    paths.append(region.get_shortest_routes(robot, shelter))
                    print(paths[-1])
        if len(paths) != len(robots):
            raise ValueError(f'Got {len(robots)} robots but only {len(paths)} paths!')

