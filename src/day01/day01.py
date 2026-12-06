from collections import Counter


def parse_input(file_name: str) -> list[int]:
    result: list[int] = []
    with open(file_name) as file:
        while line := file.readline():
            line = line.rstrip()
            result.append(int(line))

    return result


def part_1(packages_list: list[int]) -> int:
    counts: Counter[int] = Counter(packages_list)

    most_common = counts.most_common(3)

    result = 1
    for elem in most_common:
        result = result * elem[0]
        
    return result

def part_2(packages_list: list[int]) -> int:
    counts: Counter[int] = Counter(packages_list)

    most_common = counts.most_common()
    most_common.reverse()
    
    result = 1
    for elem in most_common[0:3]:
        result = result * elem[0]
        
    return result


if __name__ == '__main__':
    packages: list[int] = parse_input("input.txt")
    print(f"PART 1:", part_1(packages))
    print(f"PART 2:", part_2(packages))
