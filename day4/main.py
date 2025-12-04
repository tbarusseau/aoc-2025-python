input = open("input.txt", "r").read().strip()


def countNeighbors(grid, x, y):
    count = 0

    for i in range(-1, 2):
        for j in range(-1, 2):
            sameIndex = i == 0 and j == 0
            outOfBounds = (
                x + i < 0 or y + j < 0 or x + i >= len(grid[y]) or y + j >= len(grid)
            )

            if sameIndex or outOfBounds:
                continue

            if grid[y + j][x + i] == "@":
                count += 1

    return count


def part1(input):
    grid = [[x for x in line] for line in input.split("\n") if line.strip()]
    validCount = 0

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            isReachable = countNeighbors(grid, x, y) < 4
            if grid[y][x] == "@" and isReachable:
                validCount += 1

    return validCount


def part2(input):
    grid = [[x for x in line] for line in input.split("\n") if line.strip()]
    removedCount = 0

    while True:
        toRemove = []

        for y in range(len(grid)):
            for x in range(len(grid[y])):
                isReachable = countNeighbors(grid, x, y) < 4
                if grid[y][x] == "@" and isReachable:
                    toRemove.append((x, y))

        if len(toRemove) == 0:
            break

        for x, y in toRemove:
            removedCount += 1
            grid[y][x] = "."

    return removedCount


testInput = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
"""

print("Part 1: " + str(part1(input)))
print("Part 2: " + str(part2(input)))
