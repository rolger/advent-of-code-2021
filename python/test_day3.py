
import re
from day3 import adjacent_numbers, gear_ratios

def test_re():
    assert re.compile(r'\d').sub('.', '.90.') == '....'

def test_not_adjacent_to_a_symbol():
    assert adjacent_numbers(['....', '.90.', '....']) == []

def test_not_adjacent_to_a_symbol_in_end():
    assert adjacent_numbers(['...', '.90', '...']) == []

def test_adjacent_to_a_symbol_in_same_line():
    assert adjacent_numbers(['...', '$41.', '...']) == [41]

def test_adjacent_to_a_symbol_in_last_line():
    assert adjacent_numbers(['...', '.$41']) == [41]

def test_multiple_numbers_in_a_row():
    assert adjacent_numbers(['.....................', '..$41...233...980&...', '.....................']) == [41, 980]

def test_adjacent_to_a_symbol_in_previous_line():
    assert adjacent_numbers(['..$', '.41.', '...']) == [41]

def test_adjacent_to_a_number_previous_or_next_line():
    assert adjacent_numbers(['1...', '.41.', '..10']) == []

def test_adjacent_to_a_symbol_in_next_line():
    assert adjacent_numbers(['.....', '.479.', '..#..']) == [479]

def test_adjacent_in_input():
    assert adjacent_numbers(
        [
            '467..114..', 
            '...*......', 
            '..35..633.', 
            '......#...', 
            '617*......', 
            '.....+.58.', 
            '..592.....', 
            '......755.', 
            '...$.*....', 
            '.664.598..'
            ]) == [467, 35, 633, 617, 592, 755, 664, 598]

def test_gear_ratio_in_input():
    result = gear_ratios(
        [
            '467..114..', 
            '...*......', 
            '..35..633.', 
            '......#...', 
            '617*......', 
            '.....+.58.', 
            '..592.....', 
            '......755.', 
            '...$.*....', 
            '.664.598..'
            ])
    assert result == [[467, 35], [755, 598]]
    
    _sum = 0
    for num in result:
        _sum += num[0]*num[1]
    assert _sum == 467835
    
def test_gear_ratio_edge_cases():
    result = gear_ratios(
        [
            '100.........1.', 
            '*.....*200...*', 
            '.35..6......1.'
            ])
    assert result == [[100, 35], [200, 6], [1, 1]]    
    
