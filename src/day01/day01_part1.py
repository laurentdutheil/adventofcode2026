from typing import Counter


def parse_input(file_name: str) -> list[int]:
    result: list[int] = []
    with open(file_name) as file:
        while line := file.readline():
            line = line.rstrip()
            result.append(int(line))

    return result


def compute(packages_list: list[int]) -> int:
    counts: Counter[int] = Counter(packages_list)

    most_common = counts.most_common(3)

    result = 1
    for elem in most_common:
        result = result * elem[0]
        
    return result


if __name__ == '__main__':
    packages: list[int] = parse_input("input.txt")
    print(compute(packages))
