import sys
from pathlib import Path
from typing import Any, Set, Tuple


def get_positions(input_data: str, search_char: str) -> list[Tuple[int, int]]:
    x, y = 0, 0
    positions = []
    for c in input_data:
        if c == search_char:
            positions.append((x, y))
        x += 1
        y += 1 if c == '\n' else 0
        x = 0 if c == '\n' else x
    return positions

def solve(input_data: str) -> Any:
    positions = get_positions(input_data, '#')
    dimensions = (len(input_data.splitlines()[0]), len(input_data.splitlines()))
    positions_ht = set(positions)
    
    square_count = 0
    for pos in positions:
        max_square_size = min(dimensions[0] - pos[0], dimensions[1] - pos[1])
        for square_offset in range(1, max_square_size):
            is_square = True
            for corner_offset_factor in [(1, 0), (0, 1), (1, 1)]:
                other_corner_pos = (
                    pos[0] + corner_offset_factor[0] * square_offset,
                    pos[1] + corner_offset_factor[1] * square_offset
                )
                if not other_corner_pos in positions_ht:
                    is_square = False
                    break
            if is_square:
                square_count += 1
    return square_count


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
