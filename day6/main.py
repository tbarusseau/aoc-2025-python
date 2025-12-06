input = open("input.txt", "r").read().strip()


def parseInput(input):
    lines = input.strip().split("\n")
    rows = [[int(x) for x in " ".join(l.split()).split(" ")] for l in lines[:-1]]
    operations = " ".join(lines[-1].split()).split(" ")

    return (rows, operations)


def computeResult(rows, operations):
    count = len(rows[0])

    result = 0
    for i in range(count):
        intermediateResult = rows[0][i]
        op = operations[i]
        for numbers in rows[1:]:
            if op == "+":
                intermediateResult += numbers[i]
            elif op == "*":
                intermediateResult *= numbers[i]

        result += intermediateResult

    return result


def part1(input):
    (rows, operations) = parseInput(input)

    return computeResult(rows, operations)


def columnsToNumbers(numbers):
    maxLength = len(numbers[0])
    l = [0 for _ in range(maxLength)]

    for i in range(maxLength - 1, -1, -1):
        loop = 0
        for j, n in enumerate(numbers):
            if n[i] != " ":
                exponent = len(numbers) - loop - 1
                l[i] += int(n[i]) * (10**exponent)
            loop += 1

    for i in range(len(l)):
        if l[i] == 0:
            continue

        l[i] = str(l[i])
        while l[i][-1] == "0":
            l[i] = l[i][:-1]
        l[i] = int(l[i])

    return l


def parseInputCorrectly(input):
    input = input.strip().split("\n")

    numberLines = input[:-1]
    operationsLine = input[-1]
    operationCounts = sum([operationsLine.count(op) for op in "+*"])

    startIndex = 0
    maxIndex = len(input[0])
    loopCount = 0

    instructions = []

    while startIndex < maxIndex:
        op = operationsLine[startIndex]
        numbers = []

        maxNumberLength = 0
        for numberLine in numberLines:
            if loopCount == operationCounts - 1:
                countToFirstSpace = maxIndex - startIndex
            else:
                countToFirstSpace = numberLine[startIndex:].index(" ")

            maxNumberLength = max(maxNumberLength, countToFirstSpace)

        for numberLine in numberLines:
            numbers.append(numberLine[startIndex : startIndex + maxNumberLength])

        instructions.append([op, *columnsToNumbers(numbers)])

        startIndex += maxNumberLength + 1
        loopCount += 1

    return instructions


def part2(input):
    instructions = parseInputCorrectly(input)

    result = 0
    for instruction in instructions:
        op = instruction[0]
        intermediateResult = int(instruction[1])
        for x in instruction[2:]:
            if op == "+":
                intermediateResult += int(x)
            elif op == "*":
                intermediateResult *= int(x)
        result += intermediateResult

    return result


testInput = """123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  
"""

print("Part 1: " + str(part1(input)))
print("Part 2: " + str(part2(input)))
