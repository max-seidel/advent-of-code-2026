import sys
from pathlib import Path
from typing import Any, Dict, List
sys.path.append("..")
from lib.grid import Grid
from lib.vector import Vector2

TRACE_CONNECTIONS: Dict[str, List[Vector2]] = {
    "|": [Vector2.UP, Vector2.DOWN],
    "-": [Vector2.LEFT, Vector2.RIGHT],
    "F": [Vector2.DOWN, Vector2.RIGHT],
    "L": [Vector2.UP, Vector2.RIGHT],
    "7": [Vector2.DOWN, Vector2.LEFT],
    "J": [Vector2.UP, Vector2.LEFT],
    "#": []
}

TRACE_PRINT_TIME_FACTOR: Dict[str, int] = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

def calculate_print_time(mainboard: Grid[str]) -> int:
    print_time = 0
    
    for pos in mainboard.positions():
        trace = mainboard[pos]
        base_print_time = TRACE_PRINT_TIME_FACTOR.get(trace, 0)
        pos_factor = 1 + pos.y + 1000 * pos.x
        print_time += base_print_time * pos_factor
        
    return print_time

def solve(input_data: str) -> Any:
    mainboard = Grid.string_to_grid(input_data)
    print(mainboard)
    debug = False
    
    made_change: bool = True
    while made_change:
        made_change = False
        
        for pos in mainboard.positions():
            trace = mainboard[pos]
            if trace != ".":
                continue
            
            if debug: print(pos, " : ", trace)
            
            possible_traces = ["|", "-", "F", "L", "7", "J"]
            for offset in [Vector2.UP, Vector2.RIGHT, Vector2.DOWN, Vector2.LEFT]:
                if debug: print("\t", possible_traces, " checking ", offset)
                if not mainboard.has_value_at(pos + offset):
                    if debug: print("\t\tOut of bounds")
                    possible_traces = list(filter(lambda trace: not offset in TRACE_CONNECTIONS[trace], possible_traces))
                    continue
                
                adjacent_trace = mainboard[pos + offset]
                if adjacent_trace == ".":
                    if debug: print("\t\tIs Empty")
                    continue
                
                is_connected = (-offset) in TRACE_CONNECTIONS[adjacent_trace]
                possible_traces = list(filter(lambda trace: is_connected == (offset in TRACE_CONNECTIONS[trace]), possible_traces))
            
            if debug: print(possible_traces)
            if len(possible_traces) == 1:
                mainboard[pos] = possible_traces[0]
                made_change = True
            elif len(possible_traces) == 0:
                print("conflict!")
    
    print("Deduced:")
    print(mainboard)
      
    return calculate_print_time(mainboard)


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
