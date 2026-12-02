import sys
from pathlib import Path
from typing import Any


def solve(input_data: str) -> Any:
    counts = {c: input_data.count(c) for c in "roygbv"}
    best_order = "rvbgyo"
    
    distance = 0
    for c in best_order:
        distance += counts[c] * 6
    distance -= 5
    return distance


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
