
def second_largest(arr):

    # Step 1: Check if array has at least 2 elements
    if len(arr) < 2:
        return None

    # Step 2: Sort array in descending order
    arr.sort(reverse=True)

    # Step 3: Store the largest element
    largest = arr[0]

    # Step 4: Find the first distinct smaller element
    for num in arr:
        if num < largest:
            return num

    # Step 5: No second-largest distinct element found
    return None


# Test cases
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


# Execute test cases
for numbers, expected in test_cases:

    result = second_largest(numbers)

    if result == expected:
        print("PASS", numbers, "| Expected:", expected, "| Actual:", result)
    else:
        print("FAIL", numbers, "| Expected:", expected, "| Actual:", result)
