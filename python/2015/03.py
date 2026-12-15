with open("03.txt") as file:
    instructions = file.read()

pos = [0, 0]
visited = set()
visited.add((0, 0))

for instruction in instructions:
    if instruction == "^":
        pos[1] += 1
    elif instruction == "v":
        pos[1] -= 1
    elif instruction == ">":
        pos[0] += 1
    elif instruction == "<":
        pos[0] -= 1
    visited.add((pos[0], pos[1]))

print(f"Without Robo-Santa, {len(visited)} houses received at least one present.")

pos_santa = [0, 0]
pos_robot = [0, 0]
visited = set()
visited.add((0, 0))
instruction_number = 0

for instruction in instructions:
    if instruction_number % 2 == 0:
        if instruction == "^":
            pos_santa[1] += 1
        elif instruction == "v":
            pos_santa[1] -= 1
        elif instruction == ">":
            pos_santa[0] += 1
        elif instruction == "<":
            pos_santa[0] -= 1
        visited.add((pos_santa[0], pos_santa[1]))
    else:
        if instruction == "^":
            pos_robot[1] += 1
        elif instruction == "v":
            pos_robot[1] -= 1
        elif instruction == ">":
            pos_robot[0] += 1
        elif instruction == "<":
            pos_robot[0] -= 1
        visited.add((pos_robot[0], pos_robot[1]))
    instruction_number += 1

print(f"With Robo-Santa, {len(visited)} houses received at least one present.")