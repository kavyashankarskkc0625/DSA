# Second Largest Element in an Array

## Problem statement

Given an array of integers, find the **second-largest distinct
element**.

The word *distinct* is important: duplicate occurrences of the largest
value do not count as the second-largest value.

### Examples

  -----------------------------------------------------------------------------
  Input                                            Output Explanation
  -------------------------- ---------------------------- ---------------------
  `[12, 35, 1, 10, 34, 1]`                           `34` 35 is largest; 34 is
                                                          the next distinct
                                                          value

  `[10, 10, 5, 4]`                                    `5` The duplicate 10 is
                                                          ignored

  `[5, 5, 5]`                                        `-1` There is no second
                                                          distinct value

  `[-10, -20, -30]`                                 `-20` Works with negative
                                                          numbers
  -----------------------------------------------------------------------------

This guide uses `-1` to indicate that a second-largest distinct element
does not exist. In production code, returning `None` or raising an
exception may be a better API contract, depending on the application.

------------------------------------------------------------------------

## 1. Brute-force approach: sort, then scan

### Idea

The straightforward approach is to sort the array in descending order.
The first element is the largest. Then scan the sorted array and return
the first value that is strictly smaller than the largest.

### Step-by-step algorithm

1.  If the array has fewer than two elements, return `-1`.
2.  Sort the array in descending order.
3.  Store the first element as `largest`.
4.  Traverse the sorted array.
5.  When a value is smaller than `largest`, return it.
6.  If no such value exists, return `-1`.

### Python implementation

``` python
def second_largest_brute(arr):
    if len(arr) < 2:
        return -1

    sorted_arr = sorted(arr, reverse=True)
    largest = sorted_arr[0]

    for num in sorted_arr:
        if num < largest:
            return num

    return -1


numbers = [12, 35, 1, 10, 34, 1]
print(second_largest_brute(numbers))  # 34
```

`sorted()` creates a new list, so the original input array is not
modified.

### Dry run

Input:

``` python
arr = [12, 35, 1, 10, 34, 1]
```

After sorting in descending order:

``` text
[35, 34, 12, 10, 1, 1]
```

-   `largest = 35`
-   Check `35`: it is not smaller than the largest, so continue.
-   Check `34`: `34 < 35`, so return `34`.

### Time complexity

Let `n` be the number of elements in the array.

  Operation                                         Time
  --------------------------- --------------------------
  Sorting                                   `O(n log n)`
  Scanning the sorted array     `O(n)` in the worst case
  Overall                               **`O(n log n)`**

Sorting dominates the total running time, so the overall time complexity
is `O(n log n)`.

### Space complexity

The implementation uses `sorted()`, which creates a separate list
containing the elements. This requires **`O(n)` auxiliary space**.

> Note: Python's sorting implementation also uses temporary memory.
> Space details can vary by language and sorting implementation. For
> this Python implementation, use `O(n)` auxiliary space.

### Strengths and limitations

**Strengths** - Easy to understand and implement. - Sorting makes the
order of all elements visible. - Useful when the application needs the
entire array sorted anyway.

**Limitations** - Sorting does more work than this problem requires. -
It needs additional memory for the sorted copy. - It is less efficient
if the only goal is to find the second-largest distinct value.

------------------------------------------------------------------------

## 2. Optimized approach: one traversal

### Idea

We do not need to sort the array. We only need to remember the largest
and second-largest distinct values seen so far.

Maintain two variables:

-   `largest`: the largest value seen so far.
-   `second_largest`: the second-largest distinct value seen so far.

For every number, there are two important possibilities:

1.  **The number is greater than `largest`.**\
    The old largest becomes the new second-largest, and the current
    number becomes the largest.

2.  **The number is smaller than `largest`, but greater than
    `second_largest`.**\
    The current number becomes the new second-largest.

If the number equals `largest`, ignore it because the answer must be
distinct.

### Why initialize with negative infinity?

``` python
largest = float("-inf")
second_largest = float("-inf")
```

Negative infinity is smaller than every ordinary integer. This allows
the algorithm to work when all array values are negative.

Initializing both variables to `0` would be incorrect for arrays such as
`[-10, -20, -30]`.

### Python implementation

``` python
def second_largest_optimized(arr):
    largest = float("-inf")
    second_largest = float("-inf")

    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num

        elif num < largest and num > second_largest:
            second_largest = num

    if second_largest == float("-inf"):
        return -1

    return second_largest


numbers = [12, 35, 1, 10, 34, 1]
print(second_largest_optimized(numbers))  # 34
```

### Dry run

Input:

``` python
arr = [12, 35, 1, 10, 34, 1]
```

Initial values:

``` text
largest = -infinity
second_largest = -infinity
```

    Current number What happens                                             `largest`   `second_largest`
  ---------------- ------------------------------------------------------ ----------- ------------------
                12 12 becomes the largest                                          12          -infinity
                35 35 becomes largest; old largest (12) moves to second            35                 12
                 1 It is smaller than the current second-largest                   35                 12
                10 It is smaller than the current second-largest                   35                 12
                34 It is between largest and second-largest                        35                 34
                 1 It does not improve either value                                35                 34

Final answer: **34**

### Time complexity

Let `n` be the number of elements.

-   The algorithm visits each element once.
-   Each iteration performs a fixed number of comparisons and
    assignments.
-   Therefore, the total time complexity is **`O(n)`**.

### Space complexity

The algorithm uses only two variables, regardless of the input size.

-   `largest`: one variable.
-   `second_largest`: one variable.

Therefore, the auxiliary space complexity is **`O(1)`**.

The input array is not copied or sorted.

### Strengths and limitations

**Strengths** - Single traversal of the array. - Linear time
complexity. - Constant auxiliary space. - Does not modify the input
array. - Handles duplicates and negative values.

**Limitations** - Requires careful updates to the two variables. - The
distinct-element condition must be handled correctly. - The `-1`
sentinel can be ambiguous if `-1` is a valid answer. A production API
may prefer `None` or an exception.

------------------------------------------------------------------------

## 3. Complexity comparison

  -------------------------------------------------------------------------
  Approach             Time complexity      Auxiliary space Main operation
  --------------- -------------------- -------------------- ---------------
  Brute force             `O(n log n)`               `O(n)` Sort all
  (sort and scan)                                           elements, then
                                                            scan

  Optimized (one                `O(n)`               `O(1)` Track two
  traversal)                                                values
  -------------------------------------------------------------------------

### Which approach should you choose?

Choose the **brute-force approach** when: - You also need the complete
sorted array. - You are first learning the problem and want a simple
baseline. - Simplicity is more important than optimizing this one
operation.

Choose the **optimized approach** when: - You only need the
second-largest distinct value. - You want to minimize time and auxiliary
memory. - You are solving the problem in an interview or
performance-sensitive code.

------------------------------------------------------------------------

## 4. Real-world use cases

The second-largest-value pattern is useful whenever a system needs the
runner-up value without necessarily sorting every record.

### A. Finding the second-highest transaction

A finance application may need to identify the second-highest
transaction amount in a selected period.

Example:

``` python
transactions = [1200, 8500, 3000, 8500, 6200]
```

The largest amount is `8500`, and the second-largest distinct amount is
`6200`.

This can help with reporting, audit reviews, or identifying unusually
large transactions. Real financial systems would also need currency,
account, date, and transaction-status rules.

### B. Finding the runner-up exam score

A school system may need the second-highest distinct score in a class.

``` python
scores = [78, 95, 88, 95, 91]
```

The highest score is `95`; the second-highest distinct score is `91`.

If the requirement is instead to rank students (including ties), the
application must define how ties are handled. Finding the second
distinct score is not the same as finding the second student in a
ranking.

### C. Monitoring server or application metrics

A monitoring service may track response times from several servers and
identify the second-highest response time in a sample.

``` python
response_times = [120, 450, 210, 390, 450]
```

The second-highest distinct response time is `390` milliseconds.

This can help an engineer inspect slower services. In production
monitoring, percentiles and time-window aggregation are often more
informative than a single second-highest sample.

### D. Comparing product prices

An online shopping application may find the second-highest distinct
price among a set of products.

``` python
prices = [499, 1299, 899, 1299, 749]
```

The second-highest distinct price is `899`.

The application would need to decide whether to compare prices before or
after discounts, taxes, and currency conversion.

### E. Identifying the runner-up model score

An ML evaluation pipeline may compare model scores and identify the
second-highest distinct score.

``` python
model_scores = [0.82, 0.91, 0.87, 0.91, 0.89]
```

The second-highest distinct score is `0.89`.

For real model evaluation, the score type, metric direction (higher or
lower is better), and tie-handling rules must be defined.

------------------------------------------------------------------------

## 5. Test cases

Use these cases to check correctness:

  Input                        Expected result What it checks
  -------------------------- ----------------- --------------------------
  `[12, 35, 1, 10, 34, 1]`                `34` Normal unsorted input
  `[10, 10, 5, 4]`                         `5` Duplicate largest value
  `[5, 4, 3, 2, 1]`                        `4` Descending order
  `[1, 2, 3, 4, 5]`                        `4` Ascending order
  `[-10, -20, -30]`                      `-20` All-negative input
  `[10, 10, 10]`                          `-1` No second distinct value
  `[5]`                                   `-1` One element
  `[5, 5, 4]`                              `4` Duplicate maximum
  `[-1, -1, -2]`                          `-2` Valid answer is `-2`

You can run both implementations against the same test cases:

``` python
test_cases = [
    ([12, 35, 1, 10, 34, 1], 34),
    ([10, 10, 5, 4], 5),
    ([5, 4, 3, 2, 1], 4),
    ([1, 2, 3, 4, 5], 4),
    ([-10, -20, -30], -20),
    ([10, 10, 10], -1),
    ([5], -1),
    ([5, 5, 4], 4),
    ([-1, -1, -2], -2),
]

for arr, expected in test_cases:
    brute_result = second_largest_brute(arr)
    optimized_result = second_largest_optimized(arr)

    assert brute_result == expected, (
        f"Brute failed for {arr}: got {brute_result}, expected {expected}"
    )
    assert optimized_result == expected, (
        f"Optimized failed for {arr}: "
        f"got {optimized_result}, expected {expected}"
    )

print("All test cases passed!")
```

------------------------------------------------------------------------

## 6. Key interview takeaways

1.  Clarify whether "second largest" means the second-largest
    **distinct** value.
2.  Start with a correct brute-force approach.
3.  Ask whether sorting is necessary when only two values are needed.
4.  Use two variables to maintain the largest and second-largest values.
5.  Test duplicates, negative values, one-element arrays, and arrays
    with no second distinct value.
6.  Explain why the optimized solution is `O(n)` time and `O(1)`
    auxiliary space.

**Final takeaway:** Sorting is a valid baseline, but a single traversal
is better when the only required result is the second-largest distinct
element.
