"""
===============================================================================
LeetCode 128 — Longest Consecutive Sequence (Medium)
Pattern: HashSet + "Start of a Streak" Detection
===============================================================================

1. PLAIN-ENGLISH PROBLEM
   Given an unsorted list of integers (`nums`), return the length of the
   longest run of consecutive numbers (increasing by 1 each step) that exist
   anywhere in the list—even if they aren't sitting next to each other.

   The catch: Your solution must run in O(n) time (no sorting, since sorting
   takes O(n log n)). Also, duplicates do NOT extend the streak.

   Real-world analogy:
   Imagine dumping a messy pile of numbered raffle tickets onto a table. You
   want to find the longest unbroken chain of consecutive ticket numbers (like
   1, 2, 3, 4) without taking the time to sort the whole pile first.

   Example:
   nums = [100, 4, 200, 1, 3, 2] -> 4  (the streak is 1, 2, 3, 4)

2. WHY NOT THE SLOW WAY (BRUTE FORCE)?
   - Picking each number and scanning the whole list for `n + 1`, `n + 2`, ...
     repeats the same work over and over and takes O(n^2) time.
   - Sorting first takes O(n log n), which violates the O(n) requirement.

3. THE THEORY / TOOL: HashSet + Start-of-Streak Check
   - Convert `nums` into a set: `num_set = set(nums)`.
     This automatically removes duplicates and makes membership checks
     (`x in num_set`) take O(1) time.
   - Only start counting from a number `n` when it is the TRUE START of a
     streak: `(n - 1) not in num_set`.
   - If `(n - 1)` IS in `num_set`, skip `n`—it sits in the middle (or end) of
     a streak that will already be counted from its true starting number.
   - When `n` is a start, count upward with a `while` loop while
     `(n + length) in num_set`, incrementing `length` by 1 each step.

4. PSEUDOCODE (STEP-BY-STEP LOGIC)
   1. Create `num_set = set(nums)`.
   2. Set `longest = 0`.
   3. Loop through each `n` in `num_set`:
      - If `(n - 1) not in num_set`:
        - Set `length = 0`.
        - While `(n + length) in num_set`:
          - `length += 1`
        - Update `longest = max(longest, length)`.
   4. Return `longest`.

5. TIME & SPACE COMPLEXITY
   - Time:  O(n)
            Building `num_set` takes O(n). Even though there is a `while` loop
            inside the `for` loop, each number in `num_set` is visited by the
            `while` loop at most once because counting only begins at true
            streak starts (`(n - 1) not in num_set`).
   - Space: O(n)
            `num_set` stores up to n unique integers from `nums`.

6. WORKED TRACE: nums = [100, 4, 200, 1, 3, 2]
   num_set = {100, 4, 200, 1, 3, 2}
   longest = 0

   - n = 100: is 99 in num_set? NO (start!)
     * length = 0: 100 in set -> length = 1
     * 101 in set? NO -> stop
     * longest = max(0, 1) = 1
   - n = 4:   is 3 in num_set? YES -> skip
   - n = 200: is 199 in num_set? NO (start!)
     * length = 0: 200 in set -> length = 1
     * 201 in set? NO -> stop
     * longest = max(1, 1) = 1
   - n = 1:   is 0 in num_set? NO (start!)
     * length = 0: 1 in set -> length = 1
     * 2 in set -> length = 2
     * 3 in set -> length = 3
     * 4 in set -> length = 4
     * 5 in set? NO -> stop
     * longest = max(1, 4) = 4
   - n = 3:   is 2 in num_set? YES -> skip
   - n = 2:   is 1 in num_set? YES -> skip

   Return 4

7. PYTHON PITFALLS TO AVOID
   - Writing `while (n + length) < num_set:` instead of `in num_set`.
     Comparing an integer to a set raises a `TypeError`.
   - Unindenting the `while` loop or `longest = max(...)` outside the
     `if (n - 1) not in num_set:` block. That runs the loop on non-starting
     numbers and causes `UnboundLocalError` (if `length` wasn't set yet) or
     uses a stale `length` from an earlier iteration.
   - Forgetting to loop over `num_set` instead of `nums` (looping over `nums`
     still works for correctness, but repeats the start check on duplicates).
   - Forgetting the `if (n - 1) not in num_set:` guard altogether, which
     turns the solution back into O(n^2) on long streaks.
   - Forgetting `def` in the function header.

8. ONE-SENTENCE RULE TO REMEMBER
   "Put the numbers in a set, and only count upward with a `while` loop when
    `(n - 1) not in num_set` so every streak is measured exactly once in O(n)."
===============================================================================
"""


def longestConsecutive(nums):
    # To self-test: delete everything inside this function and rewrite from scratch.
    num_set = set(nums)
    longest = 0

    for n in num_set:
        if (n - 1) not in num_set:
            length = 0
            while (n + length) in num_set:
                length += 1
            longest = max(longest, length)

    return longest


if __name__ == "__main__":
    test_cases = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([1, 2, 0, 1], 3),
        ([], 0),
        ([5], 1),
        ([-1, 0, 1, -2], 4),
    ]

    for nums, expected in test_cases:
        result = longestConsecutive(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] nums={nums} -> got {result}, expected {expected}")