import sys

def scratchcards_points(line):
    _card, points = line.split(':')
    winning, having = points.split('|')
    rest_nums = [int(x) for x in having.split()]

    points = 0
    for winner in winning.split():
        if int(winner) in rest_nums:
            points +=1
    
    return 0 if points == 0 else pow(2, points-1)


def solution1():
    _sum = 0
    with open('day4.txt') as fp:
        for line in fp:
            _sum += scratchcards_points(line)

    print(_sum)

def solution2():
    _sum = 0
    with open('day4.txt') as fp:
        for line in fp:
            _sum += scratchcards_points(line)

    print(_sum)


if __name__ == "__main__":
    args = sys.argv
    # args[0] = current file
    # args[1] = function name
    globals()[args[1]]()
