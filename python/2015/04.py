import hashlib

INPUT = b"iwrupvqb"

five = False
six = False
i = 1
while not five or not six:
    string = f"{i}"
    hashed = hashlib.md5(INPUT + string.encode()).hexdigest()
    # print(f"The hash of {i} is {hashed}")
    if not five and hashed[0:5] == "00000":
        five = i
    if not six and hashed[0:6] == "000000":
        six = i
    i += 1
print(f"The lowest positive number that produces a hash that starts with 5 zeroes is {five}.")
print(f"The lowest positive number that produces a hash that starts with 6 zeroes is {six}.")
