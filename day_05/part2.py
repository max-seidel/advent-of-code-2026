import sys
from pathlib import Path
from typing import Any, List, Set


def perform_instruction_on(current_value: int, instruction: str) -> int:
    if instruction.startswith('*'):
        next_value = current_value * int(instruction[1:])
    elif instruction.startswith('/'):
        next_value = int(current_value / int(instruction[1:]))
    elif instruction == "oct":
        next_value = int(oct(current_value)[2:])
    elif instruction == "bksp":
        next_value = int(current_value / 10)
    elif instruction.find("->") != -1:
        a, b = instruction.split('->')[0], instruction.split('->')[1]
        next_value = int(str(current_value).replace(a, b))
    else:
        next_value = current_value * 10 + int(instruction)

    return next_value if next_value < 10000 else current_value


def compute_instructions_to_depth(current_value: int, available_instructions: str, max_depth: int, current_depth: int = 0, recipies: Set[int] = set(), already_explored: Set[int] = set()) -> None:
    if current_value in recipies:
        print("hi", end='')
        return
    print("  ", end='')
    #already_explored.add(next_value)
    recipies.add(current_value)
    if current_depth >= max_depth:
        return

    for instruction in available_instructions:
        #print(current_depth)
        next_value: int = perform_instruction_on(current_value, instruction)
        compute_instructions_to_depth(next_value, available_instructions, max_depth, current_depth+1, recipies=recipies, already_explored=already_explored)


def iter_compute_instructions_to_depth(available_instructions: str, max_depth: int) -> None:
    recipies = set()
    
    queue = [0]
    while queue:
        current_value = queue.pop(0)
        
        if current_value in recipies:
            continue
        recipies.add(current_value)
        
        if len(queue) > max_depth:
            continue

        for instruction in available_instructions:
            next_value: int = perform_instruction_on(current_value, instruction)
            queue.append(next_value)
    
    return recipies


def solve(input_data: str) -> Any:
    available_instructions = input_data[1:-1].replace('[', '').replace(' ', '').split("]")
    print(f"Available Instructions: {available_instructions}")
    recipies = iter_compute_instructions_to_depth(available_instructions, 99999999)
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
