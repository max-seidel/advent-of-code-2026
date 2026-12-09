import sys
from pathlib import Path
from typing import Any


def solve(input_data: str) -> Any:
    lines = input_data.splitlines()
    seed = lines[0].split()[1]
    pw_start = int(lines[1].split()[-1])
    pw_len = int(lines[2].split()[-1])
    pw_end = pw_start + pw_len
    
    seed_extended = str(seed)
    i = 1
    while len(seed_extended) < pw_end:
        extend = seed_extended[i-1:2*i-1]
        # print(i, extend)
        seed_extended += extend[::-1]
        i += 1
    
    return seed_extended[pw_start-1:pw_end-1]


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
