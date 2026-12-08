import math


def generate(seed, start, length):
    seed = list(seed)
    i = 0
    while len(seed) < start + length:
        selection = seed[i:i+(i+1)]
        selection.reverse()
        seed += selection
        i += 1
    start -= 1
    return "".join(seed[start:start+length])

def calculate(seed, start, length):
    def find_source(seed, position):
        #If the position is part of the seed, return the character, else map it to its source
        if position <= len(seed):
            return seed[int(position - 1)]
        #Find the chunk it is part of:
        chunk = math.ceil(-(1/2) + math.sqrt((1/4) - 2*(len(seed) - position)))
        #Find the location in the chunk
        offset = position - (len(seed) + (1/2) * (chunk - 1) * (chunk))
        #Find the source
        source = chunk + (chunk - offset)
        return find_source(seed, source)
    return "".join([find_source(seed, i) for i in range(start, start + length)])


file = open("Input.txt")
seed = file.readline().removeprefix("Seed: ").removesuffix("\n")
start = int(file.readline().removeprefix("Password start: "))
length = int(file.readline().removeprefix("Password length: "))

print(f"{seed=} {start=} {length=}")
print(calculate("abcde", 60, 8))
print(calculate(seed, start, length))
print(calculate(seed, start + 100000000000000, length))