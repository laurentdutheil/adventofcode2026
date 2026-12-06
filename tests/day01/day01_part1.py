from day01.day01_part1 import parse_input, compute


def test_day01():
    packages: list[int] = parse_input("day01/test_input.txt")
    
    result = compute(packages)
    
    assert result == 186276
    
