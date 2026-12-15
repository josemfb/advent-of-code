paper = 0
ribbon = 0

with open("02.txt") as instructions:
    for instruction in instructions:
        sides = [int(side) for side in instruction.split("x")]

        side_a = sides[0] * sides[1]
        side_b = sides[0] * sides[2]
        side_c = sides[1] * sides[2]
        paper += 2*side_a + 2*side_b + 2*side_c + min(side_a, side_b, side_c)

        perimeter_a = 2*sides[0] + 2*sides[1]
        perimeter_b = 2*sides[0] + 2*sides[2]
        perimeter_c = 2*sides[1] + 2*sides[2]
        ribbon += min(perimeter_a, perimeter_b, perimeter_c)
        ribbon += sides[0] * sides[1] * sides[2]

print(f"The elves should order {paper} square feet of paper.")
print(f"The elves should order {ribbon} feet of ribbon.")
