import sys
from typing import Tuple

from helpers.helpers import read_file
import re

colours = ['r', 'o', 'y', 'g', 'b', 'v']
barcode_sequences = None
longest_sequence_length = -1

def strip_end_wildcards(barcode: str) -> str:
    return barcode.rstrip('?')


def get_barcode_sequences(barcode: str) -> set[str]:
    global barcode_sequences
    global longest_sequence_length
    if barcode_sequences is not None:
        return barcode_sequences
    sequences = set(re.split(r'\?+', barcode))
    if '' in sequences:
        sequences.remove('')
    barcode_sequences = sequences
    for sequence in sequences:
        if len(sequence) > longest_sequence_length:
            longest_sequence_length = len(sequence)
    return sequences


def verify_pattern(barcode: str, pattern: str, has_potential=False) -> bool:
    if pattern == '':
        return False
    if not has_potential:
        for sequence in get_barcode_sequences(barcode):
            if sequence not in pattern + pattern:  # account for the fact the pattern can repeat
                return False
    for i in range(len(barcode)):
        b_char = barcode[i]
        p_char = pattern[i % len(pattern)]
        if b_char == p_char or b_char == '?' or (p_char == '?' and has_potential):
            continue
        else:
            return False
    return True


def get_potential_patterns_unwrap(args: Tuple[str, str]) -> list[str]:
    return get_potential_patterns(*args)


def get_potential_patterns(barcode: str, pattern: str) -> list[str]:
    if len(pattern) < longest_sequence_length:
        return []
    if '?' not in pattern:
        if verify_pattern(barcode, pattern):
            return [pattern]
        else:
            return []
    if not verify_pattern(barcode, pattern, has_potential=True):
        return []
    first_wildcard = pattern.index('?')
    for colour in colours:
        for p in get_potential_patterns(barcode, pattern[:first_wildcard] + colour + pattern[first_wildcard + 1:]):
            return [p]
    return []


def find_pattern(barcode: str) -> str:
    for i in range(len(barcode)):
        print(i)
        result = get_potential_patterns(barcode, barcode[:i + 1])
        if len(result) > 0:
            return result[0]
    return ''


def parse_barcode(barcode: str) -> int:
    if re.fullmatch(r"^(?:[r?]+|[o?]+|[y?]+|[g?]+|[b?]+|[v?]+)$", barcode):  # String only has one colour
        return 1
    barcode = strip_end_wildcards(barcode) # We can strip trailing wildcards
    pattern = find_pattern(barcode)
    print(pattern)
    return len(pattern)


def part_1():
    steps = 0
    for barcode in read_file():
        steps += parse_barcode(barcode)
    print(steps)


def part_2():
    full_barcode = ''
    for barcode in read_file():
        full_barcode += barcode
    print(len(full_barcode))
    print(parse_barcode(full_barcode))


if __name__ == '__main__':
    sys.setrecursionlimit(1500)
    part_2() # Making changes for part 2 broke part 1. Haven't had time to fix :(
