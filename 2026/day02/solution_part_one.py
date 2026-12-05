ROAD_BASE = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
ROAD = list(ROAD_BASE)


def solution(file_name: str) -> int:
    with open(f"2026/day02/{file_name}") as file:
        input = file.readlines()[0].strip()

    splited_input = list(input)

    position_in_road = 0
    total_distance = 0
    while len(splited_input) != 0:
        color = splited_input[0]

        while ROAD[position_in_road] != color:
            position_in_road += 1
            total_distance += 1
            if position_in_road == len(ROAD):
                position_in_road = 0

        splited_input.pop(0)

        if len(splited_input) != 0:
            if position_in_road == len(ROAD) - 1:
                position_in_road = 0
                total_distance += 1
            else:
                position_in_road += 1
                total_distance +=1

    return total_distance


if __name__ == "__main__":
    file_name = "example.txt"
    answer = solution(file_name)
    print(answer)

    file_name = "input.txt"
    answer = solution(file_name)
    print(answer)
