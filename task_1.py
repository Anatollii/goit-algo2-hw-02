from typing import List, Tuple

def find_min_max_num (numbers: List[int]) -> Tuple[int, int]:

    if not numbers:
        raise ValueError("Список не може бути порожнім")

    if len(numbers) == 1:
        return numbers[0], numbers [0]

    if len(numbers) == 2:
        if numbers[0] < numbers[1]:
            return numbers[0], numbers[1]
        else:
            return numbers[1], numbers[0]

    middle = len(numbers) // 2

    left_part = numbers[:middle]
    right_part = numbers[middle:]

    left_min, left_max = find_min_max_num(left_part)
    right_min, right_max = find_min_max_num(right_part)

    if left_min < right_min:
        final_min = left_min
    else:
        final_min = right_min

    if left_max > right_max:
        final_max = left_max
    else:
        final_max = right_max

    return final_min, final_max

if __name__ == "__main__":
    numbers = [7, 2, 9, 4, 1, 8]

    result = find_min_max_num(numbers)

    print(result)
