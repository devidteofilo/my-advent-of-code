ROAD_BASE = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
ROAD = list(ROAD_BASE)

def distance(position_in_road: int, color: str, total_distance: int) -> tuple[int, int, str]:
    if ROAD[position_in_road] == color:
        if position_in_road == len(ROAD) - 1:
            position_in_road = 0
            total_distance += 1
        else:
            position_in_road += 1
            total_distance += 1

    while ROAD[position_in_road] != color:
        position_in_road += 1
        total_distance += 1
        if position_in_road == len(ROAD):
            position_in_road = 0

    return total_distance, position_in_road, color


def solution(file_name: str) -> int:
    with open(f"2026/day02/{file_name}") as file:
        input = file.readlines()[0].strip()

    splited_input = list(input)

    position_in_road = 0
    total_distance = 0
    distance_results = []
    while len(splited_input) != 0:
        for color in splited_input:
            distance_results.append(
                distance(position_in_road=position_in_road, color=color, total_distance=total_distance)
            )

        target = max(distance_results)
        total_distance = target[0]
        position_in_road = target[1]
        splited_input.remove(target[2])
        distance_results.clear()

    return total_distance

if __name__ == "__main__":
    file_name = "example.txt"
    answer = solution(file_name)
    print(answer)

    file_name = "input.txt"
    answer = solution(file_name)
    print(answer)
