import re
import sys

def adjacent_numbers(lines):
    num_regex = re.compile(r'\d+')

    adjacent = []
    for i, line in enumerate(lines):
        prev_line = lines[i-1] if i > 0 else None
        next_line = lines[i+1] if i < len(lines)-1 else None

        for match in num_regex.finditer(line):
            neighbors = []
            if prev_line:
                neighbors.extend(prev_line[max(match.start()-1, 0):match.end()+1])
            if match.start() != 0:
                neighbors.append(line[match.start()-1:match.start()])
            if match.end() < len(line):
                neighbors.append(line[match.end():match.end()+1])
            if next_line:
                neighbors.extend(next_line[max(match.start()-1, 0):match.end()+1])

            if any(not is_symbol(x) for x in neighbors):
                adjacent.append(int(match.group()))

    return adjacent

def is_symbol(x):
    return x in '01234566789.'

def solution1():
    _sum = 0
    with open('day3.txt') as fp:
        for num in adjacent_numbers(fp.read().splitlines()):
            _sum += num

    print(_sum)

def gear_ratios(lines):
    gear_ratios = []
    for i, line in enumerate(lines):
        prev_line = lines[i-1] if i > 0 else None
        next_line = lines[i+1] if i < len(lines)-1 else None

        gear_regex = re.compile('\\*')
        for gear_match in gear_regex.finditer(line):
            r = list(range(max(0, gear_match.start()-1), min(gear_match.end()+1, len(line))))
            found = []
            found.extend(find_part_numbers(prev_line, r))
            found.extend(find_part_numbers(line, r))
            found.extend(find_part_numbers(next_line, r))
            
            if len(found) == 2:
                gear_ratios.append(found)

    return gear_ratios

def find_part_numbers(line, r):
    num_regex = re.compile(r'\d+')
    found = []
    if line:
        for num_match in num_regex.finditer(line):
            if num_match.start() in r or num_match.end()-1 in r:
                found.append(int(num_match.group()))
                
    return found

def solution2():
    _sum = 0
    with open('day3.txt') as fp:
        for num in gear_ratios(fp.read().splitlines()):
            _sum += num[0]*num[1]

    print(_sum)

if __name__ == "__main__":
    args = sys.argv
    # args[0] = current file
    # args[1] = function name
    globals()[args[1]]()