from day01.day01 import parse_input, part_1, part_2


def test_day01_part1():
    packages: list[int] = parse_input("tests/day01/test_input.txt")
    
    result = part_1(packages)
    
    assert result == 186276

def test_day01_part2():
    packages: list[int] = parse_input("tests/day01/test_input.txt")
    
    result = part_2(packages)
    
    assert result == 193050
    
