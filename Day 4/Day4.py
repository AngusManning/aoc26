import math

def find_min_instructions(barcode):
    for length in range(1, len(barcode) + 1):
        instructions = ['?'] * length
        pointer = 0
        valid = True
        for colour in barcode:
            if colour == instructions[pointer] or colour == '?':
                pass
            elif instructions[pointer] == '?':
                instructions[pointer] = colour
            else:
                valid = False
                break

            pointer = (pointer + 1) % length

        if valid: return length

        # instructions = "".join(instructions)
        # generated = (instructions * int(math.ceil(len(barcode) / length)))[:len(barcode)]
        # print(f"{barcode=} - {instructions=} - {valid=}")
        # if valid == True:
        #     for i in range(len(barcode)):
        #         if generated[i] != barcode[i] and barcode[i] != '?':
        #             print("WEE WOO WEE WOO!\n")
        #             print(f"{barcode=}-{generated=} - {instructions=}")
        #     else:
        #         min_instructions += length
        #         break

file = open("Input.txt").readlines()
# file = open("Test.txt")

min_instructions = 0
long_barcode = ""

for barcode in file:
    barcode = barcode.removesuffix("\n")
    long_barcode += barcode
    min_instructions += find_min_instructions(barcode)

print(f"{min_instructions=}")

print(f"{find_min_instructions(long_barcode)=}")
