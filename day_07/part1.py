from __future__ import annotations
import sys
from pathlib import Path
from typing import Any, List, Dict, Tuple
from lib.vector import Vector2


class Instruction:
    def get_pos(locations: Dict[str, Instruction]) -> Vector2:
        print("Called abstract!")
        return Vector2.ZERO
    
    @classmethod
    def from_instruction_string(cls, instruction_string: str) -> Instruction:
        instruction = None
        print(instruction_string)
        if instruction_string.startswith("at"):
            instruction = AbsolutePositionInstruction()
            x, y = instruction_string.split()[1].split(',')
            instruction.absolute_position = Vector2(int(x), int(y))
        elif instruction_string.startswith("between"):
            instruction = MidwayPositionInstruction()
            a, b = instruction_string.split()[1], instruction_string.split()[3]
            instruction.between = a, b
        else:
            instruction = RelativePositionInstruction()
            relative_to = instruction_string.split()[2]
            dx, dy = instruction_string.split()[0].split(',')
            instruction.relative_to_name = relative_to
            instruction.relative_position = Vector2(int(dx), int(dy))
            
        return instruction

class AbsolutePositionInstruction(Instruction):
    absolute_position: Vector2
    
    def get_pos(self, locations: Dict[str, Instruction]) -> Vector2:
        return self.absolute_position

class RelativePositionInstruction(Instruction):
    relative_to_name: str
    relative_position: Vector2
    
    def get_pos(self, locations: Dict[str, Instruction]) -> Vector2:
        return locations[self.relative_to_name].get_pos(locations) + self.relative_position

class MidwayPositionInstruction(Instruction):
    between: Tuple[Instruction, Instruction]
    
    def get_pos(self, locations: Dict[str, Instruction]) -> Vector2:
        return (locations[self.between[0]].get_pos(locations) + locations[self.between[1]].get_pos(locations)) / 2


def get_instructions(input_data: str) -> Dict[str, Instruction]:
    locations: Dict[str, Instruction] = {}
    
    for location_string in input_data.splitlines():
        location = location_string.split()[0]
        locations[location] = Instruction.from_instruction_string(" ".join(location_string.split()[2:]))
        
    return locations


def solve(input_data: str) -> Any:
    locations = get_instructions(input_data)
    
    return locations["SHOVEL"].get_pos(locations)


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
