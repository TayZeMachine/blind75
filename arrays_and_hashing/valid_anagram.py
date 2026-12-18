"""
===============================================================================
LeetCode 242 — Valid Anagram (Easy)
Pattern: HashMap / Dictionary (frequency counting)
===============================================================================

1. PLAIN-ENGLISH PROBLEM
   Given two strings (`s` and `t`), return True if they are made of the exact
   same letters in the exact same amounts (order does not matter). Otherwise
   return False.

   Real-world analogy:
   Two piles of Scrabble tiles — can you rearrange the first pile to spell
   the second word with zero leftover or missing tiles?

   Example:
   s = "anagram", t = "nagaram" -> True
   s = "rat",     t = "car"     -> False

2. WHY NOT A `set` OR THE SLOW WAY?
   - A `set` only tracks WHETHER you saw a letter, NOT how many times it appeared.
   - Sorting both strings alphabetically and comparing works, but does extra
     sorting work when we only need counts.
   - Shortcut first: if `len(s) != len(t)`, they cannot be anagrams -> return
     False immediately without doing any counting.

3. THE THEORY / TOOL: `dict` (HashMap)
   - A dictionary stores `key: value` pairs with instant O(1) lookup.
   - Here: key = letter, value = how many times it appeared (e.g. {'a': 3, 'n': 1}).
   - Using two dictionaries (`count_s` and `count_t`) keeps the logic clean:
     tally both words the exact same way, then compare `count_s == count_t`.

4. PSEUDOCODE (STEP-BY-STEP LOGIC)
   1. If `len(s)` != `len(t)`, return False.
   2. Create two empty dictionaries: `count_s` and `count_t`.
   3. Loop through each character in `s`:
      - If it's already in `count_s`, add 1 to its count.
      - Otherwise, set its count to 1.
   4. Do the same for each character in `t` using `count_t`.
   5. Return `count_s == count_t` (True if identical, False otherwise).

5. TIME & SPACE COMPLEXITY
   - Time:  O(n) -> We loop through `s` once and `t` once (dict ops are O(1)).
   - Space: O(1) -> For lowercase English letters, each dict holds at most
                    26 keys (a fixed cap). In general terms: O(k) unique chars.

6. WORKED TRACE: s = "aacc", t = "ccac"
   - Lengths: 4 == 4 (keep going)
   - count_s = {'a': 2, 'c': 2}
   - count_t = {'c': 3, 'a': 1}
   - count_s == count_t -> False

   Edge case: s = "", t = "" -> lengths 0 == 0, {} == {} -> returns True.

7. PYTHON PITFALLS TO AVOID
   - Check `if char in count_s:` (the DICT), NOT `if char in s:` (the string).
   - Dicts do NOT have `.append()` — use `count_s[char] += 1` if it exists,
     and `else: count_s[char] = 1` the first time you see a letter.
   - Watch spacing: `def isAnagram(s, t):` (space after `def`, no underscore).
   - Watch indentation: sibling lines must match space-for-space (4 spaces).
   - `return count_s == count_t` already returns True or False — no extra `if` needed.

8. ONE-SENTENCE RULE TO REMEMBER
   "When you need to compare exact counts or frequencies, use a `dict` (HashMap)
    to tally each item and compare the counts."
===============================================================================
"""


def isAnagram(s, t):
    # To self-test: delete everything inside this function and rewrite from scratch.
    if len(s) != len(t):
        return False

    count_s = {}
    count_t = {}

    for char in s:
        if char in count_s:
            count_s[char] += 1
        else:
            count_s[char] = 1

    for char in t:
        if char in count_t:
            count_t[char] += 1
        else:
            count_t[char] = 1

    return count_s == count_t


if __name__ == "__main__":
    test_cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("aacc", "ccac", False),
        ("", "", True),
        ("ab", "a", False),
    ]

    for s, t, expected in test_cases:
        result = isAnagram(s, t)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] s={s!r}, t={t!r} -> got {result}, expected {expected}")

