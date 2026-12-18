"""
===============================================================================
LeetCode 347 — Top K Frequent Elements (Medium)
Pattern: HashMap / Dictionary (frequency count) + Sort by Values
===============================================================================

1. PLAIN-ENGLISH PROBLEM
   Given a list of integers (`nums`) and an integer `k`, return the `k` numbers
   that appear most often in the list. The order you return them in does not
   matter.

   Real-world analogy:
   You have a messy stack of receipts from a coffee shop showing every drink
   ordered today, and your manager asks: "What are our top 2 best-selling
   drinks?" You only care which 2 appeared the most times.

   Example:
   nums = [1, 1, 1, 2, 2, 3], k = 2 -> [1, 2]
   (1 appears 3 times, 2 appears 2 times, 3 appears 1 time)

2. WHY NOT THE SLOW WAY (BRUTE FORCE)?
   - Repeatedly scanning the list to count each number from scratch wastes work
     on elements you've already seen.
   - Instead, do a single pass to record `{number: count}` in a dictionary,
     then rank the unique numbers by their count.

3. THE THEORY / TOOL: `dict` + `sorted(..., key=counts.get, reverse=True)`
   - Step 1 (Count): Use a dictionary mapping `{num: count}` with O(1) updates.
   - Step 2 (Rank): In Python, `sorted(counts, key=counts.get, reverse=True)`
     iterates over the KEYS of `counts`, uses `counts.get(num)` (the count /
     value) ONLY to decide their ranking from highest to lowest, and returns a
     LIST of the sorted keys.
   - Step 3 (Slice): `sorted_nums[:k]` takes the first `k` keys from that list.

   Bonus Python shortcut:
   `counts[num] = counts.get(num, 0) + 1` replaces the 4-line `if/else` block.

4. PSEUDOCODE (STEP-BY-STEP LOGIC)
   1. Create an empty dictionary `counts = {}`.
   2. Loop through each `num` in `nums`:
      - If `num` is not in `counts`, set `counts[num] = 1`.
      - Otherwise, increment `counts[num] += 1`.
   3. Sort the keys of `counts` by their values in descending order:
      `sorted_nums = sorted(counts, key=counts.get, reverse=True)`.
   4. Return the first `k` elements: `sorted_nums[:k]`.

5. TIME & SPACE COMPLEXITY
   - Time:  O(n + u log u), or O(n log n) in the worst case
            Counting all `n` numbers takes O(n). Sorting the `u` unique keys
            takes O(u log u). When every number is unique (u = n), that
            simplifies to O(n log n). Slicing `[:k]` takes O(k).
   - Space: O(n)
            In the worst case, `counts` stores up to `n` keys and `sorted_nums`
            stores a list of those `n` unique keys.

6. WORKED TRACE: nums = [5, 5, 2, 2, 2, 9, 5, 5, 1], k = 2
   - Build `counts`:
     5 -> not in counts -> {5: 1}
     5 -> in counts     -> {5: 2}
     2 -> not in counts -> {5: 2, 2: 1}
     2 -> in counts     -> {5: 2, 2: 2}
     2 -> in counts     -> {5: 2, 2: 3}
     9 -> not in counts -> {5: 2, 2: 3, 9: 1}
     5 -> in counts     -> {5: 3, 2: 3, 9: 1}
     5 -> in counts     -> {5: 4, 2: 3, 9: 1}
     1 -> not in counts -> {5: 4, 2: 3, 9: 1, 1: 1}
   - Sort keys by value descending:
     sorted_nums = [5, 2, 9, 1]
     (Tie between 9 and 1 preserves insertion order: 9 came before 1.)
   - Slice top k = 2:
     return [5, 2]

   Tie example: nums = [4, 1, -1, 2, -1, 2, 3], k = 2
   - counts = {4: 1, 1: 1, -1: 2, 2: 2, 3: 1}
   - sorted_nums = [-1, 2, 4, 1, 3]
   - return [-1, 2]

7. PYTHON PITFALLS TO AVOID
   - Don't forget `else:` after `if num not in counts: counts[num] = 1`.
     Without `else:`, `counts[num] += 1` runs immediately and every new number
     starts at 2 instead of 1.
   - `sorted(counts, key=counts.get, reverse=True)` returns a LIST of the KEYS
     (the numbers), NOT the values (the counts) and NOT a set `{}`.
   - Return a list `[...]` (which `[:k]` gives you), not a tuple `(...)`.
   - Use `reverse=True` for descending order (there is no `desc` keyword).

8. ONE-SENTENCE RULE TO REMEMBER
   "When you need the top `k` most frequent items, build a `{item: count}`
    dictionary first, sort the keys by `counts.get` in descending order, and
    slice `[:k]`."
===============================================================================
"""


def topKFrequent(nums, k):
    # To self-test: delete everything inside this function and rewrite from scratch.
    counts = {}
    for num in nums:
        if num not in counts:
            counts[num] = 1
        else:
            counts[num] += 1
    sorted_nums = sorted(counts, key=counts.get, reverse=True)
    return sorted_nums[:k]


if __name__ == "__main__":
    test_cases = [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1], 1, [1]),
        ([4, 1, -1, 2, -1, 2, 3], 2, [-1, 2]),
        ([5, 5, 2, 2, 2, 9, 5, 5, 1], 2, [5, 2]),
        ([7, 7, 7, 8, 8, 9], 1, [7]),
    ]

    for nums, k, expected in test_cases:
        result = topKFrequent(nums, k)
        # Order does not matter in LeetCode 347, so compare sorted results
        status = "PASS" if sorted(result) == sorted(expected) else "FAIL"
        print(f"[{status}] nums={nums}, k={k} -> got {result}, expected {expected}")

