from __future__ import annotations
import sys
from pathlib import Path
from typing import Any, List, Dict, Tuple
from lib.vector import Vector2
import matplotlib.pyplot as plt


class Instruction:
    name: str
    
    def get_pos(locations: Dict[str, List[Instruction]], location_position_chache: Dict[str, Vector2]) -> Vector2:
        return Vector2.ZERO
    
    @classmethod
    def from_instruction_string(cls, location_string: str) -> Dict[str, Instruction]:
        location_name, instruction_string = location_string.split()[0], " ".join(location_string.split()[2:])
        location_instructions: Dict[str, Instruction] = {}
        print(instruction_string)
        if instruction_string.startswith("at"):
            instruction = AbsolutePositionInstruction()
            instruction.name = location_name
            x, y = instruction_string.split()[1].split(',')
            instruction.absolute_position = Vector2(int(x), int(y))
            location_instructions[instruction.name] = instruction
        elif instruction_string.startswith("between"):
            instruction = MidwayPositionInstruction()
            instruction.name = location_name
            a, b = instruction_string.split()[1], instruction_string.split()[3]
            instruction.between = a, b
            
            reverse_instruction_to_b = ExtensionOfLineInstruction()
            reverse_instruction_to_b.name = b
            reverse_instruction_to_b.line = a, location_name
            
            reverse_instruction_to_a = ExtensionOfLineInstruction()
            reverse_instruction_to_a.name = a
            reverse_instruction_to_a.line = b, location_name
            
            location_instructions[instruction.name] = instruction
            location_instructions[reverse_instruction_to_b.name] = reverse_instruction_to_b
            location_instructions[reverse_instruction_to_a.name] = reverse_instruction_to_a
        else:
            dx, dy = instruction_string.split()[0].split(',')
            
            instruction = RelativePositionInstruction()
            instruction.name = location_name
            instruction.relative_to_name = instruction_string.split()[2]
            instruction.relative_position = Vector2(int(dx), int(dy))
            
            reverse_instruction = RelativePositionInstruction()
            reverse_instruction.name = instruction.relative_to_name
            reverse_instruction.relative_to_name = location_name
            reverse_instruction.relative_position = -Vector2(int(dx), int(dy))
            
            location_instructions[instruction.name] = instruction
            location_instructions[reverse_instruction.name] = reverse_instruction
            
        return location_instructions

class AbsolutePositionInstruction(Instruction):
    absolute_position: Vector2
    
    def get_pos(self, locations: Dict[str, List[Instruction]], location_position_chache: Dict[str, Vector2]) -> Vector2:
        return self.absolute_position

class RelativePositionInstruction(Instruction):
    relative_to_name: str
    relative_position: Vector2
    
    def get_pos(self, locations: Dict[str, List[Instruction]], location_position_chache: Dict[str, Vector2]) -> Vector2:
        if self.name in location_position_chache:
            return location_position_chache[self.name]
        
        relative_to_pos: Vector2 | None = None
        for location_instruction in locations:
            if location_position_chache.has(self.relative_to_name):
                break
            relative_to_pos = location_instruction.get_pos(locations, location_position_chache)
                
        
        return location_position_chache[self.name]

class MidwayPositionInstruction(Instruction):
    between: Tuple[str, str]
    
    def get_pos(self, locations: Dict[str, List[Instruction]], location_position_chache: Dict[str, Vector2]) -> Vector2:
        if self.name in location_position_chache:
            return location_position_chache[self.name]
        location_position_chache[self.name] = (locations[self.between[0]].get_pos(locations, location_position_chache) + locations[self.between[1]].get_pos(locations, location_position_chache)) / 2
        return location_position_chache[self.name]

class ExtensionOfLineInstruction(Instruction):
    line: Tuple[str, str]
    
    def get_pos(self, locations: Dict[str, List[Instruction]], location_position_chache: Dict[str, Vector2]) -> Vector2:
        if self.name in location_position_chache:
            return location_position_chache[self.name]
        pos_1, pos_2 = locations[self.line[0]].get_pos(locations, location_position_chache), locations[self.line[1]].get_pos(locations, location_position_chache)
        location_position_chache[self.name] = pos_2 + (pos_2 - pos_1)
        return location_position_chache[self.name]


def get_instructions(input_data: str) -> Dict[str, List[Instruction]]:
    location_instructions: Dict[str, List[Instruction]] = {}
    
    for location_string in input_data.splitlines():
        for location_name, instruction in Instruction.from_instruction_string(location_string).items():
            location_instructions[location_name] = location_instructions.get(location_name, []) + [instruction]
        
    return location_instructions


def solve(input_data: str) -> Any:
    location_instructions: Dict[str, List[Instruction]] = get_instructions(input_data)
    location_position_chache: Dict[str, Vector2] = {}
    
    for location_name in location_instructions:
        for location_instruction in location_instructions[location_name]:
            try:
                location_instruction.get_pos(location_instructions, location_position_chache)
            except:
                pass
    
    print(location_position_chache)
    
    plt.figure(figsize=(10, 10))
    plt.scatter([pos.x for pos in location_position_chache.values()], [pos.y for pos in location_position_chache.values()])
    plt.show()


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
