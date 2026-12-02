class Robot:
    def __init__(self, waypoints: str):
        self.waypoints = waypoints
        self.waypoint_offsets = dict()
        for i in range(len(waypoints)):
            self.waypoint_offsets[waypoints[i]] = i
        self.current_position = 0
        self.distance_traveled = 0

    def travel_to_next_waypoint(self, next_waypoint: str):
        if len(next_waypoint) != 1:
            raise Exception('waypoints need to be 1 character')
        if next_waypoint not in self.waypoints:
            raise Exception(f'waypoint {next_waypoint} does not exist')
        next_position = self.waypoint_offsets[next_waypoint]
        distance = (next_position - self.current_position) % len(self.waypoints)
        if distance == 0:
            distance = len(self.waypoints)
        self.distance_traveled += distance
        # print(f'traveling from {self.waypoints[self.current_position]} to {next_waypoint}, distance is {distance}')
        self.current_position = next_position

    def travel_waypoints(self, waypoints: str):
        for waypoint in waypoints:
            self.travel_to_next_waypoint(waypoint)
        print(f'done traveling along {len(waypoints)} waypoints, distance traveled is {self.distance_traveled}')

    def reset(self):
        self.current_position = 0
        self.distance_traveled = 0


def rearrange_route(waypoints: str, route: str):
    desired_order = waypoints[0] + "".join(reversed(waypoints[1:]))
    new_route = ""
    for waypoint in desired_order:
        if waypoint in route:
            new_route += route.count(waypoint) * waypoint
    return new_route


if __name__ == '__main__':
    waypoints = 'roygbv'
    robot = Robot(waypoints)
    print('part 1')

    with open('input.txt') as f:
        for line in f:
            robot.travel_waypoints(line.strip())
            robot.reset()

    print('part 2')
    with open('input.txt') as f:
        for line in f:
            route = line.strip()
            new_route = rearrange_route(waypoints, route)
            print(f'rearranged route {route} to {new_route}')
            robot.travel_waypoints(new_route)
            robot.reset()
