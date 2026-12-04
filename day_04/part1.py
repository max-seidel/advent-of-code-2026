import sys
from pathlib import Path
from typing import Any


def get_reprint_cost(barcode: str) -> int:
    barcode = list(barcode)
    for instruction_count in range(1, len(barcode)):
        is_possible = True
        instructions = ["_"] * instruction_count
        current_instruction_index = 0
        for i, char in enumerate(barcode):
            current_instruction_index = i % instruction_count
            
            if char == "?":
                continue
            if instructions[current_instruction_index] == "_":
                instructions[current_instruction_index] = char
                continue
            if instructions[current_instruction_index] == char:
                continue
            
            is_possible = False
            break
        
        if is_possible:
            return instruction_count
        
    return len(barcode)


def solve(input_data: str) -> Any:
    return sum([get_reprint_cost(barcode.strip()) for barcode in input_data.splitlines()])


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
