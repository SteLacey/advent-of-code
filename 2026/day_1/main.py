from typing import Tuple

from helpers.helpers import read_file_ints

def sort_counts(ids: list[int], reverse: bool) -> list[Tuple[int, int]]:
    counts = map(lambda x: (x, ids.count(x)), set(ids))
    return sorted(counts, key=lambda x: x[1], reverse=reverse)

def part_1():
    ids = read_file_ints()
    sorted_counts = sort_counts(ids, True)
    print(sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0])

def part_2():
    ids = read_file_ints()
    sorted_counts = sort_counts(ids, False)
    print(sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0])

if __name__ == "__main__":
    part_1()
    part_2()