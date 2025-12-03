import itertools


input = open("input.txt", "r").read().strip()

# Initial, naive solution which works for part1:
# def findLargestVoltage(bank, count):
#     return max((int("".join(l)) for l in itertools.combinations(bank, count)))


def computeMaxVoltage(bank, count):
    num = 0
    start = 0

    for remaining in range(count, 0, -1):
        end = len(bank) - remaining
        biggestDigit = max(bank[start : end + 1])
        biggestDigitIndex = bank[start : end + 1].find(biggestDigit)
        start += biggestDigitIndex + 1
        num = num * 10 + int(biggestDigit)

    return num


def part1(input):
    return sum((computeMaxVoltage(bank, 2) for bank in input.split("\n")))


def part2(input):
    return sum((computeMaxVoltage(bank, 12) for bank in input.split("\n")))


testInput = """987654321111111
811111111111119
234234234234278
818181911112111
"""

print("Part 1: " + str(part1(input)))
print("Part 2: " + str(part2(input)))
