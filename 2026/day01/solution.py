from collections import Counter


def solution(file_name: str) -> int:
    with open(f'2026/day01/{file_name}') as file:
        raw_data = file.readlines()

        numbers = []
        for position in range(len(raw_data)):
            numbers.append(int(raw_data[position].replace('\n', '')))

        counted_data = Counter(numbers)

        most_commnos = counted_data.most_common(3)
        first_most_common = most_commnos[0][0]
        second_most_common = most_commnos[1][0]
        third_most_common = most_commnos[2][0]

        return first_most_common * second_most_common * third_most_common


if __name__ == '__main__':
    file_name = 'example.txt'
    print('Runing solution for the example.txt:')
    answer = solution(file_name)
    print(answer)

    file_name = 'input.txt'
    print('Running solution for the input.txt:')
    answer = solution(file_name)
    print(answer)
