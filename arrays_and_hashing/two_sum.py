"""
===============================================================================
LeetCode 1 — Two Sum (Easy)
Pattern: HashMap / Dictionary (single-pass complement lookup)
===============================================================================

1. PLAIN-ENGLISH PROBLEM
   Given a list of numbers (`nums`) and a `target` number, find two DIFFERENT
   items in the list that add up to `target`, and return their positions
   (indices) as a list `[index1, index2]`.
   (Assume there is exactly one valid answer.)

   Real-world analogy:
   You have a £10 voucher and a rack of items with price tags. You want the
   exact pair of items whose prices add up to £10, and you write down WHICH
   slots (indices) on the rack they are sitting in.

   Example:
   nums = [2, 7, 11, 15], target = 9 -> [0, 1] (because nums[0] + nums[1] = 2 + 7 = 9)

2. WHY NOT THE SLOW WAY (BRUTE FORCE)?
   - Checking every number against every other number requires a nested loop:
     O(n^2) time. For 10,000 numbers, that's up to ~50 million comparisons.
   - Instead of scanning forward for a partner, flip the math:
     if you're looking at `num`, the ONLY number that can complete the pair is
     `complement = target - num`.

3. THE THEORY / TOOL: `dict` (HashMap)
   - A `set` only remembers WHETHER you saw a number — NOT where it was.
   - A `dict` stores `{number: index}` pairs with instant O(1) lookup.
   - As you walk through `nums` once with `enumerate(nums)`:
     1. Compute `complement = target - num`.
     2. Ask if `complement` is ALREADY in `seen`.
     3. Check BEFORE adding the current number so you never match an element
        with itself.

4. PSEUDOCODE (STEP-BY-STEP LOGIC)
   1. Create an empty dictionary `seen = {}`.
   2. Loop through each index `i` and number `num` in `nums`:
      - Calculate `complement = target - num`.
      - If `complement` is already in `seen`, return `[seen[complement], i]`.
      - Otherwise, store `seen[num] = i`.

5. TIME & SPACE COMPLEXITY
   - Time:  O(n) -> We loop through `nums` once. Calculating `target - num`,
                    checking `if complement in seen`, and storing `seen[num] = i`
                    are all O(1) operations.
   - Space: O(n) -> In the worst case (pair is at the very end), we store nearly
                    every number and its index inside `seen`.

6. WORKED TRACE: nums = [3, 2, 4], target = 6
   - Start: seen = {}
   - i = 0, num = 3 -> complement = 6 - 3 = 3 -> 3 in {}? No! -> seen = {3: 0}
     (Why it doesn't return [0, 0]: we checked BEFORE adding index 0.)
   - i = 1, num = 2 -> complement = 6 - 2 = 4 -> 4 in {3: 0}? No! -> seen = {3: 0, 2: 1}
   - i = 2, num = 4 -> complement = 6 - 4 = 2 -> 2 in {3: 0, 2: 1}? Yes (at index 1)!
     -> returns [1, 2] (because 2 + 4 = 6)

   Duplicate edge case: nums = [3, 3], target = 6
   - i = 0, num = 3 -> complement = 3 -> not in seen -> seen = {3: 0}
- i = 1, num = 3 -> complement = 3 -> YES, at index 0 -> returns [0, 1]

7. PYTHON PITFALLS TO AVOID
   - Put `complement = target - num` INSIDE the `for` loop (not before it),
     otherwise `num` isn't defined yet (`NameError`) and it won't recalculate.
   - Watch parameter order: `def twoSum(nums, target):` (list first, target second).
   - Check `if complement in seen:` BEFORE `seen[num] = i` (never after).
   - Return `[seen[complement], i]` (the two indices), not the dictionary itself.
   - Keep indentation consistent (4 spaces).

8. ONE-SENTENCE RULE TO REMEMBER
   "When you need to find a pair that hits a target in one pass, store
    `{number: index}` in a `dict` and check if `target - num` is already inside
    before adding the current number."
===============================================================================
"""


def twoSum(nums, target):
    # To self-test: delete everything inside this function and rewrite from scratch.
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i


if __name__ == "__main__":
    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([-1, -2, -3, -4, -5], -8, [2, 4]),
        ([0, 4, 3, 0], 0, [0, 3]),
    ]

    for nums, target, expected in test_cases:
        result = twoSum(nums, target)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] nums={nums}, target={target} -> got {result}, expected {expected}")

