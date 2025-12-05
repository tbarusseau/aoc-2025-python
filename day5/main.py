from re import I


input = open("input.txt", "r").read().strip()


def isInRange(range, value):
    [lowerBound, upperBound] = range

    return lowerBound <= value <= upperBound


def parseInput(input):
    [ranges, ingredients] = input.split("\n\n")

    ranges = [
        (int(a), int(b)) for a, b in [range.split("-") for range in ranges.split("\n")]
    ]
    ingredients = [int(a) for a in ingredients.strip().split("\n")]

    return (ranges, ingredients)


def part1(input):
    (ranges, ingredients) = parseInput(input)

    freshCount = 0
    for ingredient in ingredients:
        if any(isInRange(range, ingredient) for range in ranges):
            freshCount += 1

    return freshCount


def mergeRanges(ranges):
    if not ranges:
        return []

    sortedRanges = sorted(ranges, key=lambda x: x[0])

    merged = [sortedRanges[0]]

    for current in sortedRanges[1:]:
        last = merged[-1]

        if current[0] <= last[1] + 1:
            merged[-1] = (last[0], max(last[1], current[1]))
        else:
            merged.append(current)

    return merged


def part2(input):
    (ranges, _) = parseInput(input)

    aggregatedRanges = mergeRanges(ranges)

    return sum(b - a + 1 for (a, b) in aggregatedRanges)


# testInput = """3-5
# 10-14
# 16-20
# 12-18

# 1
# 5
# 8
# 11
# 17
# 32
# """

print("Part 1: " + str(part1(input)))
print("Part 2: " + str(part2(input)))
