import sys
from pathlib import Path
from typing import Any
from math import sqrt, ceil

def i_from_c(c: int, seed_length: int) -> float:
    return 0.5*(sqrt(8*c - 8*seed_length + 1) - 3)

def solve(input_data: str) -> Any:
    lines = input_data.splitlines()
    seed = lines[0].split()[1]
    seed = "0123456789"
    pw_start = int(lines[1].split()[-1]) - 1 #100000000000000
    pw_len = int(lines[2].split()[-1])
    pw_end = pw_start + pw_len
    
    seed_extended = str(seed)
    i = 0
    password = ""
    for c in range(pw_start, pw_end):
        target_i = i_from_c(c, len(seed))
        while i < ceil(target_i):
            extend = seed_extended[i-1:2*i-1]
            seed_extended += extend[::-1]
            i += 1
        
        c_start = 0.5*int(target_i)*int(target_i+1)
        char_at_c = seed_extended[c_equiv]
        password += char_at_c

    return seed_extended[pw_start:pw_end]


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
