from helpers.helpers import read_file_string

waypoints = "roygbv"

def dist_to_next(a: str, b: str) -> int:
    wp_count = waypoints.__len__()
    pos_a = waypoints.index(a)
    pos_b = waypoints.index(b)
    return ((pos_b - pos_a + wp_count - 1) % wp_count) + 1


def part_1(steps: str):
    start = waypoints[0]
    total_steps = 0
    for w in steps:
        total_steps += dist_to_next(start, w)
        start = w
    print(total_steps)


def part_2():
    steps = read_file_string()
    steps = sorted(steps, key=lambda x: (waypoints.index(x) - 1) % 6, reverse=True)
    steps_str = ''.join(steps)
    part_1(steps_str)


if __name__ == "__main__":
    part_1(read_file_string())
    part_2()