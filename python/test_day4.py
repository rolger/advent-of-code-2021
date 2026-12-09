from day4 import scratchcards_points

def test_count_from_given_examples_with_one_winning_number():
    assert scratchcards_points('Card 4: 41 92 73 84 69 | 59 84 76 51 58  5 54 83') == 1

def test_count_from_given_examples_with_no_winning_number():
    assert scratchcards_points('Card 5: 87 83 26 28 32 | 88 30 70 12 93 22 82 36') == 0
    assert scratchcards_points('Card 6: 31 18 13 56 72 | 74 77 10 23 35 67 36 11') == 0

def test_count_from_given_examples_with_four_winning_number():
    assert scratchcards_points('Card 1: 41 48 83 86 17 | 83 86  6 31 17  9 48 53') == 8

def test_count_from_given_examples_with_two_winning_number():
    assert scratchcards_points('Card 2: 13 32 20 16 61 | 61 30 68 82 17 32 24 19') == 2
    assert scratchcards_points('Card 3:  1 21 53 59 44 | 69 82 63 72 16 21 14  1') == 2