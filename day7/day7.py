from dataclasses import dataclass
from enum import Enum, auto

class InstructionType(Enum):
    ABSOLUTE = auto()
    RELATIVE = auto()
    BETWEEN = auto()

@dataclass
class Instruction:
    type: InstructionType
    x: int | None = None
    y: int | None = None
    reference: str | None = None
    dx: int | None = None
    dy: int | None = None
    a: str | None = None
    b: str | None = None

def parse_instruction(lines: list[str]) -> dict[str, Instruction]:
    instructions = {}

    for line in lines:
        parts = line.split()
        name = parts[0]
        if 'at' in line:
            coords = line.split()[-1].split(',')
            coords = [int(coords[0]), int(coords[1])]
            instructions[name] = Instruction(InstructionType.ABSOLUTE, coords[0], coords[1])
        elif 'between' in line:
            parts = line.split()
            a, b = parts[-3], parts[-1]
            instructions[name] = Instruction(InstructionType.BETWEEN, a=a, b=b)
        elif 'from' in line:
            offset = line.split()[2].split(',')
            reference = line.split()[-1]
            instructions[name] = Instruction(InstructionType.RELATIVE, reference=reference, dx = int(offset[0]), dy=int(offset[1]))
    
    return instructions

with open("input.txt") as fp:
    data = fp.readlines()

instructions = parse_instruction(data)

for k, v in instructions.items():
    print(f"{k}: {v}")

cache: dict[str, tuple[int, int]] = {}

def resolve(location: str) -> tuple[int, int]:
    if location in cache:
        return cache[location]

    instruction = instructions[location]

    if instruction.type == InstructionType.ABSOLUTE:
        assert instruction.x is not None and instruction.y is not None
        result = (instruction.x, instruction.y)

    elif instruction.type == InstructionType.RELATIVE:
        assert instruction.reference is not None
        assert instruction.dx is not None and instruction.dy is not None
        x, y = resolve(instruction.reference)
        result = (x + instruction.dx, y + instruction.dy)

    elif instruction.type == InstructionType.BETWEEN:
        assert instruction.a is not None and instruction.b is not None
        ax, ay = resolve(instruction.a)
        bx, by = resolve(instruction.b)
        result = ((ax + bx) // 2, (ay + by) // 2)

    else:
        raise ValueError(f"Unknown instruction type: {instruction.type}")

    cache[location] = result
    return result

print(resolve('SHOVEL'))