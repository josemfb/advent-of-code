with open("05.txt") as file:
    instructions =  [line.strip() for line in file.readlines()]

# instructions = ["ugknbfddgicrmopn", "aaa", "jchzalrnumimnmhp", "haegwjzuvuyypxyu", "dvszwmarrgswjxmb"]

### Part 1
nice_strings = 0
for string in instructions:
    vowels = 0
    twice = False
    dissallowed = False
    for i in range(len(string)-1):
        if string[i] in ["a", "e", "i", "o", "u"]:
            vowels += 1
        if string[i] == string[i+1]:
            twice = True
        if string[i:i+2] in ["ab", "cd", "pq", "xy"]:
            dissallowed = True
    if string[-1] in ["a", "e", "i", "o", "u"]:
        vowels += 1
    if vowels >= 3 and twice and not dissallowed:
        nice_strings += 1
print(f"There are {nice_strings} nice strings.")

### Part 2
nice_strings = 0
for string in instructions:
    twice = False
    repeated = False
    for i in range(len(string)-1):
        if string[i:i+2] in string[i+2:]:
            twice = True
        if string[i:i+1] == string[i+2:i+3]:
            repeated = True
    if twice and repeated:
        nice_strings += 1
print(f"There are {nice_strings} nice strings.")
