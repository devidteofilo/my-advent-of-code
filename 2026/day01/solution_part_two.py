from collections import Counter


def solution(file_name: str) -> int:
    with open(f'2026/day01/{file_name}') as file:
        raw_data = file.readlines()

    numbers = []
    for position in range(len(raw_data)):
        numbers.append(int(raw_data[position].replace('\n', '')))

    counted_numbers = Counter(numbers)

    most_common = counted_numbers.most_common(len(counted_numbers))

    first_least_common = most_common[-1][0]
    second_least_common = most_common[-2][0]
    third_least_common = most_common[-3][0]

    return first_least_common * second_least_common * third_least_common


if __name__ == '__main__':
    file_name = 'example.txt'
    answer = solution(file_name)
    print(answer)

    file_name = 'input.txt'
    answer = solution(file_name)
    print(answer)
