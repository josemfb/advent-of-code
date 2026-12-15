with open("01.txt") as file:
    instructions = file.read()

floor = 0
position = 1
basement = False

for instruction in instructions:
    if instruction == "(":
        floor += 1
    elif instruction == ")":
        floor -= 1

    if floor == -1 and not basement:
        print(f"Instruction {position} takes Santa to the basement.")
        basement = True
    position += 1

print(f"Santa ends on the floor {floor}.")
