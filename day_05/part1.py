import sys
from pathlib import Path
from typing import Any, List, Set


def perform_instruction_on(current_value: int, instruction: str) -> int:
    if instruction.startswith('*'):
        return current_value * int(instruction[1:])
    if instruction.startswith('/'):
        return int(current_value / int(instruction[1:]))
    if instruction == "oct":
        return int(oct(current_value)[2:])
    if instruction == "bksp":
        return int(current_value / 10)
    if instruction.find("->") != -1:
        a, b = instruction.split('->')[0], instruction.split('->')[1]
        return int(str(current_value).replace(a, b))
    return current_value * 10 + int(instruction)


def compute_instructions_to_depth(current_value: int, available_instructions: str, max_depth: int, current_depth: int = 0, recipies: Set[int] = set()) -> None:
    recipies.add(current_value)
    if current_depth >= max_depth:
        return

    for instruction in available_instructions:
        next_value: int = perform_instruction_on(current_value, instruction)
        compute_instructions_to_depth(next_value, available_instructions, max_depth, current_depth+1, recipies=recipies)


def solve(input_data: str) -> Any:
    available_instructions = input_data[1:-1].replace('[', '').replace(' ', '').split("]")
    print(f"Available Instructions: {available_instructions}")
    recipies = set()
    compute_instructions_to_depth(0, available_instructions, 3, recipies=recipies)
    return sum(list(recipies))


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
