from collections import Counter

with open("01.txt") as file:
    instructions =  [int(line.strip()) for line in file.readlines()]

counts = Counter(instructions)

top_3 = counts.most_common(3)
mult_top = top_3[0][0] * top_3[1][0] * top_3[2][0]
print(f"The three most common IDs, multiplied, give {mult_top}")

bot_3 = counts.most_common()[:-4:-1]
mult_bot = bot_3[0][0] * bot_3[1][0] * bot_3[2][0]
print(f"The three least common IDs, multiplied, give {mult_bot}")
