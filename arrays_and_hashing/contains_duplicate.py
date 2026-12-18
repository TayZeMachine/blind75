"""
===============================================================================
LeetCode 217 — Contains Duplicate (Easy)
Pattern: HashSet (instant O(1) lookup)
===============================================================================

1. PLAIN-ENGLISH PROBLEM
   Given a list of numbers (`nums`), return True if ANY number shows up more
   than once. Return False if every number is unique.

   Real-world analogy:
   You're a bouncer writing down names at a door. You just want to catch if
   the same person tries to walk in twice.

   Example:
   [1, 2, 3, 1] -> True  (1 appears twice)
   [1, 2, 3, 4] -> False (every number is unique)

2. WHY NOT THE SLOW WAY (BRUTE FORCE / LIST / SORTING)?
   - Comparing every number to every other number: up to ~50 million checks
     for 10,000 items.
   - Storing seen items in a regular Python `list` ([]): asking `if num in seen`
     still forces Python to scan from the start every time — slow as it grows.
   - Sorting first: extra unnecessary work when order doesn't matter at all.

3. THE THEORY / TOOL: `set`
   - A `list` ([]) keeps order and ALLOWS duplicates. Scanning it is O(n).
   - A `set` (set()) is an unordered bag of UNIQUE items only. Asking
     `if num in seen` is an instant O(1) jump regardless of how big it gets.
   - Important: you must check BEFORE adding, otherwise you never catch the
     duplicate.

4. PSEUDOCODE (STEP-BY-STEP LOGIC)
   1. Create an empty `seen` set.
   2. Loop through each `num` in `nums`:
      - If `num` is already in `seen`, immediately return True.
      - Otherwise, add `num` to `seen`.
   3. If the loop finishes without finding a duplicate, return False.

5. TIME & SPACE COMPLEXITY
   - Time:  O(n) -> In the worst case (no duplicates), we walk the list once,
                    and each set lookup/add is O(1).
   - Space: O(n) -> In the worst case (all unique), we store every number in `seen`.

6. WORKED TRACE: nums = [-5, 5]
   - Start: seen = set()
   - num = -5 -> not in seen -> seen.add(-5) -> seen = {-5}
   - num =  5 -> not in seen -> seen.add(5)  -> seen = {-5, 5}
   - Loop ends -> returns False (seen.add ran twice)

   Edge case: nums = [] -> loop doesn't run -> returns False automatically.

7. PYTHON PITFALLS TO AVOID
   - Booleans are capitalized: `True` / `False` (NOT `true` / `false`).
   - Use `seen.add(num)` to add to a set (NOT `seen += num`).
   - Watch indentation: everything inside the function is indented 4 spaces.

8. ONE-SENTENCE RULE TO REMEMBER
   "When you need to check if you've seen something before, use a `set` for
    instant lookups while you loop through the list once."
===============================================================================
"""


def containsDuplicate(nums):
    # To self-test: delete everything inside this function and rewrite from scratch.
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([-5, 5], False),
        ([], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
    ]

    for nums, expected in test_cases:
        result = containsDuplicate(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] nums={nums} -> got {result}, expected {expected}")

