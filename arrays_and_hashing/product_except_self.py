"""
===============================================================================
LeetCode 238 — Product of Array Except Self (Medium)
Pattern: Prefix & Suffix Products (Two-Pass Array Traversal)
===============================================================================

1. PLAIN-ENGLISH PROBLEM
   Given a list of integers (`nums`), return a new list `answer` of the exact
   same length where each position `answer[i]` holds the product (multiplication)
   of every number in `nums` EXCEPT `nums[i]`.

   The catch: You are NOT allowed to use division (`/`).

   Real-world analogy:
   4 kids stand in a line, each holding a number. Each kid wants to know the
   result of multiplying everyone else's numbers together—leaving their own out.

   Example:
   nums = [1, 2, 3, 4] -> [24, 12, 8, 6]
   (index 0 skips 1: 2*3*4 = 24, index 1 skips 2: 1*3*4 = 12, etc.)

2. WHY NOT THE SLOW WAY (BRUTE FORCE)?
   - A nested loop (for each `i`, loop through every `j != i` and multiply)
     repeats the same multiplications over and over and takes O(n^2) time.
   - Instead, notice that "every other number" splits into two halves:
     answer[i] = (product of everything to the LEFT) * (product to the RIGHT)

3. THE THEORY / TOOL: Prefix & Suffix Running Products
   - Pass 1 (left -> right): Carry a running `prefix` product. Store it in
     `answer[i]` first, then multiply `prefix` by `nums[i]`.
   - Pass 2 (right -> left): Carry a running `suffix` product. Multiply
     `answer[i]` by `suffix` using `*=`, then multiply `suffix` by `nums[i]`.
   - Initialize both `prefix` and `suffix` to `1` (the multiplicative identity)
     because multiplying by `1` leaves numbers unchanged.
   - `range(len(nums) - 1, -1, -1)` means:
     start at last index, stop right before `-1` (so index `0` is included),
     and step backward by `-1`.

4. PSEUDOCODE (STEP-BY-STEP LOGIC)
   1. Create `answer = [1] * len(nums)`.
   2. Set `prefix = 1`.
   3. Loop `i` from `0` to `len(nums) - 1`:
      - `answer[i] = prefix`
      - `prefix = prefix * nums[i]`
   4. Set `suffix = 1`.
   5. Loop `i` from `len(nums) - 1` down to `0`:
      - `answer[i] = answer[i] * suffix`
      - `suffix = suffix * nums[i]`
   6. Return `answer`.

5. TIME & SPACE COMPLEXITY
   - Time:  O(n)
            Two separate single passes through `nums` (n + n = 2n -> O(n)).
            Every step inside the loops is O(1).
   - Space: O(1) extra space
            Aside from the required `answer` output list, we only store two
            single variables (`prefix` and `suffix`).

6. WORKED TRACE: nums = [1, 2, 3, 4]
   Initial: answer = [1, 1, 1, 1]

   Pass 1 (left -> right), prefix = 1:
   - i = 0 (nums[0]=1): answer[0] = 1, prefix = 1 * 1 = 1  -> [1, 1, 1, 1]
   - i = 1 (nums[1]=2): answer[1] = 1, prefix = 1 * 2 = 2  -> [1, 1, 1, 1]
   - i = 2 (nums[2]=3): answer[2] = 2, prefix = 2 * 3 = 6  -> [1, 1, 2, 1]
   - i = 3 (nums[3]=4): answer[3] = 6, prefix = 6 * 4 = 24 -> [1, 1, 2, 6]

   Pass 2 (right -> left), suffix = 1:
   - i = 3 (nums[3]=4): answer[3] *= 1  (= 6),  suffix = 1  * 4 = 4  -> [1, 1, 2, 6]
   - i = 2 (nums[2]=3): answer[2] *= 4  (= 8),  suffix = 4  * 3 = 12 -> [1, 1, 8, 6]
   - i = 1 (nums[1]=2): answer[1] *= 12 (= 12), suffix = 12 * 2 = 24 -> [1, 12, 8, 6]
   - i = 0 (nums[0]=1): answer[0] *= 24 (= 24), suffix = 24 * 1 = 24 -> [24, 12, 8, 6]

   Return [24, 12, 8, 6]

7. PYTHON PITFALLS TO AVOID
   - Using `=` instead of `*=` in Pass 2 (`answer[i] = suffix`) overwrites and
     erases the left-side `prefix` products from Pass 1. Always use `*=`.
   - Updating `prefix`/`suffix` BEFORE storing into `answer[i]` accidentally
     includes `nums[i]` in its own slot.
   - Initializing `answer`, `prefix`, or `suffix` to `0` wipes out the whole
     product to `0`. Always initialize to `1`.
   - Using parentheses `nums(i)` instead of square brackets `nums[i]` for list
     indexing.
   - Forgetting `-1` as the stop value in `range(len(nums) - 1, -1, -1)` skips
     index `0` (using `0` as stop cuts off at index `1`).

8. ONE-SENTENCE RULE TO REMEMBER
   "When you need the product of everything except the current index without
    division, do a left-to-right prefix pass and a right-to-left suffix pass,
    multiplying both into `answer[i]`."
===============================================================================
"""


def productExceptSelf(nums):
    # To self-test: delete everything inside this function and rewrite from scratch.
    answer = [1] * len(nums)

    prefix = 1
    for i in range(len(nums)):
        answer[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]

    return answer


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4], [24, 12, 8, 6]),
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
        ([2, 3, 4], [12, 8, 6]),
        ([0, 0], [0, 0]),
        ([5, 2], [2, 5]),
    ]

    for nums, expected in test_cases:
        result = productExceptSelf(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] nums={nums} -> got {result}, expected {expected}")