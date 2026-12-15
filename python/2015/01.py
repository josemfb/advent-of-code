with open("01.txt") as f:
    instructions = f.read()

position = 0

for instruction in instructions:
    if instruction == "(":
        position += 1
    elif instruction == ")":
        position -= 1

print(f"Santa is on the floor {position}")
