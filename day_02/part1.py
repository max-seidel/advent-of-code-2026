import sys
from pathlib import Path
from typing import Any


def solve(input_data: str) -> Any:
    color_order = "roygbvroygbv"
    current_col = 'r'
    
    distance = 0
    for i in range(len(input_data)):
        next_col = input_data[i]
        order_starting_from_current = color_order[color_order.find(current_col)+1:]
        order_ending_at_next = order_starting_from_current[:order_starting_from_current.find(next_col)+1]
        #print(f"Current: {current_col}, Next: {next_col}, Order: {order_starting_from_current}, Ending at next: {order_ending_at_next}")
        distance += len(order_ending_at_next)
        current_col = next_col
    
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
