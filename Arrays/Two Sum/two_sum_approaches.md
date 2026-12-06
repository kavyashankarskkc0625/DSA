# Two Sum --- Brute Force and Optimized Approaches

## 1. Problem statement

Given an integer array `nums` and an integer `target`, return the
**indices** of two different elements whose values add up to `target`.

Assumptions (matching the common interview problem): - Exactly one valid
pair exists. - The same array element cannot be used twice. - The answer
may be returned in either index order.

### Examples

  --------------------------------------------------------------------------
  Input                      Output                  Explanation
  -------------------------- ----------------------- -----------------------
  `nums = [2, 7, 11, 15]`,   `[0, 1]`                `2 + 7 = 9`
  `target = 9`                                       

  `nums = [3, 2, 4]`,        `[1, 2]`                `2 + 4 = 6`
  `target = 6`                                       

  `nums = [3, 3]`,           `[0, 1]`                Two different indices
  `target = 6`                                       contain 3
  --------------------------------------------------------------------------

The problem asks for **indices**, not the values themselves.

------------------------------------------------------------------------

## 2. Brute-force approach: check every pair

### Idea

Try every possible pair of different elements. If their sum equals the
target, return their indices.

-   The outer loop chooses the first element at index `i`.
-   The inner loop chooses a later element at index `j`.
-   Check whether `nums[i] + nums[j] == target`.

The inner loop starts at `i + 1` to avoid comparing an element with
itself and checking the same pair twice.

### Python implementation

``` python
def two_sum_brute(nums, target):
    n = len(nums)

    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]

    return []


nums = [2, 7, 11, 15]
target = 9
print(two_sum_brute(nums, target))  # [0, 1]
```

The function returns an empty list if no pair is found. The common
interview problem assumes exactly one valid pair exists.

### Dry run

Input:

``` python
nums = [2, 7, 11, 15]
target = 9
```

    `i`   `j`   `nums[i]`   `nums[j]`   Sum Result
  ----- ----- ----------- ----------- ----- ------------------------
      0     1           2           7     9 Match; return `[0, 1]`

The function stops as soon as it finds a valid pair.

### Time complexity

Let `n` be the number of elements. In the worst case, the algorithm
checks every pair. The number of pairs is:

\[ `\frac{n(n-1)}{2}`{=tex} \]

Ignoring constants and lower-order terms, the time complexity is
**`O(n²)`**.

### Space complexity

The algorithm uses only a fixed number of variables and does not create
a data structure proportional to the input size.

-   Auxiliary space: **`O(1)`**.
-   The returned pair has only two indices, so output space is also
    constant: `O(1)`.

### Strengths and limitations

**Strengths** - Straightforward to understand and implement. - Does not
require an additional data structure. - Useful as a baseline for
checking an optimized implementation.

**Limitations** - Checks many pairs that do not match. - Becomes slow as
the input grows because its running time is quadratic.

------------------------------------------------------------------------

## 3. Optimized approach: hash map (Python dictionary)

### Idea

Instead of trying every pair, calculate the value needed to complete the
target.

\[ `\text{complement}`{=tex} = `\text{target}`{=tex} -
`\text{current number}`{=tex} \]

Store each previously visited number and its index in a dictionary
called `seen`.

For each element: 1. Calculate its complement. 2. Check whether that
complement is already in `seen`. 3. If it is, return the stored index
and the current index. 4. Otherwise, store the current number and its
index.

### Python implementation

``` python
def two_sum_optimized(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []


nums = [2, 7, 11, 15]
target = 9
print(two_sum_optimized(nums, target))  # [0, 1]
```

### Understand `enumerate()`

``` python
for i, num in enumerate(nums):
```

`enumerate()` provides both the index and the value.

For `nums = [2, 7, 11]`:

    `i` (index)   `num` (value)
  ------------- ---------------
              0               2
              1               7
              2              11

### Understand the dictionary

For example:

``` python
seen = {
    2: 0,
    7: 1
}
```

-   Dictionary key: number from the array.
-   Dictionary value: index where that number appeared.

This lets us check whether a complement has appeared before and retrieve
its index.

### Why check before inserting the current number?

The order matters:

``` python
if complement in seen:
    return [seen[complement], i]

seen[num] = i
```

We check first so that the current element cannot match itself. This
also correctly handles duplicate values.

For `nums = [3, 3]` and `target = 6`: - First `3`: complement is `3`,
but it is not in the dictionary yet. Store `{3: 0}`. - Second `3`:
complement is `3`, which is already stored at index `0`. Return
`[0, 1]`.

### Dry run

Input:

``` python
nums = [2, 7, 11, 15]
target = 9
```

Initial dictionary: `seen = {}`

  ---------------------------------------------------------------------------
     Iteration    Index `i`      Current   Complement Dictionary   Action
                                   `num`              before check 
  ------------ ------------ ------------ ------------ ------------ ----------
             1            0            2            7 `{}`         7 is
                                                                   absent;
                                                                   store
                                                                   `2: 0`

             2            1            7            2 `{2: 0}`     2 exists;
                                                                   return
                                                                   `[0, 1]`
  ---------------------------------------------------------------------------

At the second iteration, the dictionary contains the earlier value `2`
at index `0`. The current value is `7` at index `1`, so the pair adds up
to `9`.

### Time complexity

Let `n` be the number of elements.

-   The algorithm traverses the array once: `O(n)`.
-   Dictionary lookup is `O(1)` on average.
-   Dictionary insertion is `O(1)` on average.

Therefore, the expected/average time complexity is **`O(n)`**.

In unusual worst-case hash-collision scenarios, dictionary operations
can take longer; interview analysis conventionally describes this
solution as average-case `O(n)`.

### Space complexity

In the worst case, the dictionary can store up to `n` numbers and their
indices.

Therefore, auxiliary space complexity is **`O(n)`**.

### Strengths and limitations

**Strengths** - Much faster on average than checking every pair. - Only
one traversal is needed. - Handles duplicate values correctly when
lookup happens before insertion.

**Limitations** - Uses additional memory for the dictionary. - Relies on
average constant-time dictionary operations. - Returns the first
matching pair it encounters; it does not enumerate every possible pair.

------------------------------------------------------------------------

## 4. Complexity comparison

  -------------------------------------------------------------------------
  Approach             Time complexity      Auxiliary space Main idea
  --------------- -------------------- -------------------- ---------------
  Brute force                  `O(n²)`               `O(1)` Check every
                                                            pair

  Optimized (hash       `O(n)` average               `O(n)` Look up the
  map)                                                      required
                                                            complement
  -------------------------------------------------------------------------

### Which approach should you choose?

Use brute force when: - You are first learning the problem. - The input
is very small. - You want a simple baseline implementation.

Use the hash map approach when: - The input can be large. - You need
efficient lookup for the complementary value. - Extra memory is
acceptable in exchange for faster average execution.

------------------------------------------------------------------------

## 5. Real-world use cases

Two Sum is a useful pattern for finding two values that jointly satisfy
a target. These are simplified examples; real applications need
additional business rules and validation.

### A. E-commerce budget matching

A shopping application may look for two products whose prices add up to
a customer's budget.

``` python
prices = [120, 250, 400, 650]
budget = 900
```

The prices `250` and `650` add up to `900`. A real product system would
also account for currency, discounts, tax, availability, and whether two
products can be purchased together.

### B. Financial reconciliation

A finance tool may search for two ledger entries that sum to a known
amount. Two Sum can help with simple matching, although real
reconciliation usually needs dates, currencies, references, and rules
for many-entry combinations.

### C. Payment or invoice matching

A payment-processing workflow may look for two amounts that together
match an invoice total. The same complement lookup pattern can be used
for candidate matching, followed by checks for account, currency,
status, and transaction identity.

### D. Resource or capacity pairing

A scheduling or allocation system may look for two resources whose
capacities add up to a required total. For example, two machines with
capacities of 4 and 6 units meet a requirement of 10 units. Actual
allocation must also consider compatibility and availability.

### E. Data analysis

An analyst may search for two measurements that sum to a target total,
or use the same hash-map pattern as part of a larger pair-searching
task.

------------------------------------------------------------------------

## 6. Test cases

These tests assume exactly one valid pair exists. Since either index
order is acceptable, compare returned indices as sets.

  `nums`                     `target` Expected indices   Scenario
  ------------------------ ---------- ------------------ ----------------------------
  `[2, 7, 11, 15]`                  9 `{0, 1}`           Basic case
  `[3, 2, 4]`                       6 `{1, 2}`           Pair not at the beginning
  `[3, 3]`                          6 `{0, 1}`           Duplicate values
  `[1, 5, 3, 7]`                   12 `{1, 3}`           Pair near the end
  `[-1, -2, -3, -4, -5]`           -8 `{2, 4}`           Negative values
  `[0, 4, 3, 0]`                    0 `{0, 3}`           Two zeros
  `[1, 2, 3, 4]`                    7 `{2, 3}`           Last two elements
  `[5, 5, 5, 5]`                   10 `{0, 1}`           Repeated values
  `[-3, 4, 3, 90]`                  0 `{0, 2}`           Negative and positive pair
  `[1000000, 2000000]`        3000000 `{0, 1}`           Large values

### Test both implementations

Place the two function definitions above this test code in the same
Python file:

``` python
test_cases = [
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),
    ([3, 3], 6, [0, 1]),
    ([1, 5, 3, 7], 12, [1, 3]),
    ([-1, -2, -3, -4, -5], -8, [2, 4]),
    ([0, 4, 3, 0], 0, [0, 3]),
    ([1, 2, 3, 4], 7, [2, 3]),
    ([5, 5, 5, 5], 10, [0, 1]),
    ([-3, 4, 3, 90], 0, [0, 2]),
    ([1000000, 2000000], 3000000, [0, 1]),
]

for nums, target, expected in test_cases:
    brute_result = two_sum_brute(nums, target)
    optimized_result = two_sum_optimized(nums, target)

    assert set(brute_result) == set(expected), (
        f"Brute force failed: nums={nums}, target={target}, "
        f"got={brute_result}, expected={expected}"
    )

    assert set(optimized_result) == set(expected), (
        f"Optimized failed: nums={nums}, target={target}, "
        f"got={optimized_result}, expected={expected}"
    )

print("All test cases passed!")
```

------------------------------------------------------------------------

## 7. Debugging with VS Code breakpoints

### Brute-force solution

Set a breakpoint on:

``` python
if nums[i] + nums[j] == target:
```

Inspect: - `i`: first index. - `j`: second index. - `nums[i]`: first
value. - `nums[j]`: second value. - `target`: required sum.

Step through the nested loops with **F10 (Step Over)**.

### Optimized solution

Set a breakpoint on:

``` python
complement = target - num
```

Inspect: - `i`: current index. - `num`: current value. - `complement`:
value needed to reach the target. - `seen`: previously visited values
and their indices.

Step through the loop and watch how `seen` changes after each iteration.

------------------------------------------------------------------------

## 8. Key interview takeaways

1.  Clarify that the question asks for indices, not values.
2.  Do not use the same index twice.
3.  Start with brute force: check every pair.
4.  Recognize that the complement is `target - num`.
5.  Use a dictionary to remember previously visited values and their
    indices.
6.  Check for the complement **before** inserting the current value.
7.  Explain the trade-off: the optimized approach improves average time
    from `O(n²)` to `O(n)`, using `O(n)` extra space.

**Final takeaway:** Brute force searches through pairs. The optimized
solution remembers what it has already seen, so it can look up the
required complement instead of searching the array again.
