import sys
from typing import Any
from pathlib import Path


def solve(input_data: str) -> Any:
    data = []
    counts = {}
    for line in input_data.split('\n'):
        if not line: continue
        data.append(int(line))
        counts[data[-1]] = counts.get(data[-1], 0) + 1
    
    total_max = 1
    for i in range(3):
        current_max_count = min(counts.values())
        current_max = -1
        for pot_max in data:
            if counts.get(pot_max) == current_max_count:
                current_max = pot_max
                break
        total_max *= current_max
        counts.pop(current_max)
    
    return total_max


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")
    


if __name__ == "__main__":
    main()
