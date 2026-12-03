def read_file() -> list[str]:
    with open('input.txt') as f:
        return [l.strip() for l in f.readlines()]


def read_file_ints() -> list[int]:
    with open('input.txt') as f:
        return [int(i) for i in f.readlines()]


def read_file_string() -> str:
    with open('input.txt') as f:
        return f.read()
