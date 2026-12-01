from typing import Tuple

from helpers.helpers import read_file_ints

def sort_counts(ids: list[int], reverse: bool) -> list[Tuple[int, int]]:
    counts = map(lambda x: (x, ids.count(x)), set(ids))
    return sorted(counts, key=lambda x: x[1], reverse=reverse)

def parse_and_multiply(reverse_sort: bool):
    ids = read_file_ints()
    sorted_counts = sort_counts(ids, reverse_sort)
    print(sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0])

def part_1():
    parse_and_multiply(True)

def part_2():
    parse_and_multiply(False)

if __name__ == "__main__":
    part_1()
    part_2()