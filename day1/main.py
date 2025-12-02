input = open("input.txt", "r").read()


def part1(input):
    r = 0
    dial = 50

    for line in input.strip().split("\n"):
        if line[0] == "L":
            dial = (dial - int(line[1:])) % 100
        else:
            dial = (dial + int(line[1:])) % 100

        if dial == 0:
            r += 1

    print(r)


def part2(input):
    r = 0
    dial = 50

    for line in input.strip().split("\n"):
        dir = line[0]
        v = int(line[1:])

        if v >= 100:
            r += v // 100
            v = v % 100

        if dir == "R":
            dial = dial + v
            if dial >= 100:
                r += 1
        else:
            dial = dial - v
            if dial <= 0:
                r += 1

        dial = dial % 100

    print(r)


part1(input)
part2(input)
