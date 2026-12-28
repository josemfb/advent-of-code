import re

with open("06.txt") as file:
    instructions =  [re.search(r"(\D+)\s(\d+),(\d+)\D+(\d+),(\d+)", line.strip()).groups() for line in file.readlines()]


### Part 1
lights = [[False for x in range(1000)] for y in range(1000)]

for instruction in instructions:
    for x in range(int(instruction[1]),int(instruction[3])+1):
        for y in range(int(instruction[2]),int(instruction[4])+1):
            if instruction[0] == "turn on":
                lights[x][y] = True
            elif instruction[0] == "turn off":
                lights[x][y] = False
            else:
                lights[x][y] = not lights[x][y]

turned_on = 0
for x in range(1000):
    for y in range(1000):
        if lights[x][y]:
            turned_on += 1

print(f"There are {turned_on} lights turned on.")



### Part 2
lights = [[0 for x in range(1000)] for y in range(1000)]

for instruction in instructions:
    for x in range(int(instruction[1]),int(instruction[3])+1):
        for y in range(int(instruction[2]),int(instruction[4])+1):
            if instruction[0] == "turn on":
                lights[x][y] += 1
            elif instruction[0] == "turn off" and lights[x][y] > 0:
                lights[x][y] -= 1
            elif instruction[0] == "toggle":
                lights[x][y] += 2

lightness = 0
for x in range(1000):
    for y in range(1000):
        lightness += lights[x][y]

print(f"The total brightness is {lightness}.")