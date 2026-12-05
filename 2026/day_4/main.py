from helpers.helpers import read_file
import re

colours = ['r', 'o', 'y', 'g', 'b', 'v']

def strip_end_wildcards(barcode: str) -> str:
    return barcode.rstrip('?')


def verify_pattern(barcode: str, pattern: str) -> bool:
    if pattern == '':
        return False
    for i in range(len(barcode)):
        b_char = barcode[i]
        p_char = pattern[i % len(pattern)]
        if b_char == p_char or b_char == '?':
            continue
        else:
            return False
    return True


def replace_last_wildcard(pattern: str) -> list[str]:
    patterns = []
    if '?' not in pattern:
        return [pattern]
    last_wildcard = pattern.index('?')
    for color in colours:
        for p in replace_last_wildcard(pattern[:last_wildcard] + color + pattern[last_wildcard+1:]):
            patterns.append(p)
    return patterns


def find_pattern_recurse(barcode: str, pattern: str) -> str:
    print(len(pattern))
    if pattern == '':
        return find_pattern_recurse(barcode, barcode[0])
    if '?' in pattern:
        potential_patterns = replace_last_wildcard(pattern)
        for p in potential_patterns:
            if verify_pattern(barcode, p):
                return p
    elif verify_pattern(barcode, pattern):
            return pattern
    return find_pattern_recurse(barcode, pattern + barcode[len(pattern)])


def parse_barcode(barcode: str) -> int:
    if re.fullmatch(r"^(?:[r?]+|[o?]+|[y?]+|[g?]+|[b?]+|[v?]+)$", barcode):  # String only has one colour
        return 1
    barcode = strip_end_wildcards(barcode) # We can strip trailing wildcards
    return len(find_pattern_recurse(barcode, ''))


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
    part_1()
