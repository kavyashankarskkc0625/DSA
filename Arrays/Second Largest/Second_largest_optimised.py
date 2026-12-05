def second_largest_number(numbers):
    if len(numbers) < 2:
        return None

    largest = second = float("-inf")

    for n in numbers:
        if n > largest:
            second = largest
            largest = n

        elif largest > n > second:
            second = n

    if second == float("-inf"):
        return None

    return second



test_cases = [
    ([10, 20, 30], 20),
    ([10, 5, 20, 8, 30, 20], 20),
    ([5, 5, 4], 4),
    ([10, 10, 10], None),
    ([-10, -5, -20], -10),
    ([-1, -2, -3], -2),
    ([100, 50], 50),
    ([1], None),
    ([], None),
    ([7, 7, 8, 8, 9], 8),
    ([100, 100, 90, 80], 90),
    ([-5, -5, -10], -10),
    ([0, -1, -2], -1),
    ([1000000, 999999, 1000001], 1000000)
]


for numbers, expected in test_cases:

    result = second_largest_number(numbers)

    if result == expected:
        print("PASS", numbers, "Expected:", expected, "Actual:", result)
    else:
        print("FAIL", numbers, "Expected:", expected, "Actual:", result)