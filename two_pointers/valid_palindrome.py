"""
===============================================================================
LeetCode 125 — Valid Palindrome (Easy)
Pattern: Two Pointers (Opposite Ends)
===============================================================================

1. PLAIN-ENGLISH PROBLEM
   Given a string (`s`), return `True` if it reads the exact same forwards and
   backwards after:
   - Converting all uppercase letters to lowercase.
   - Ignoring everything that isn't a letter or a number (spaces, commas,
     colons, punctuation, etc.).
   Return `False` otherwise.

   Real-world analogy:
   Imagine writing a sentence on a strip of paper, erasing all spaces and
   punctuation, lowercasing every letter, and checking whether it looks
   identical when you hold it up to a mirror.

   Examples:
   - s = "A man, a plan, a canal: Panama" -> True  ("amanaplanacanalpanama")
   - s = "race a car"                     -> False ("raceacar")

2. WHY NOT THE SLOW WAY (BRUTE FORCE)?
   - Building a new cleaned string and comparing it to its reverse
     (`cleaned == cleaned[::-1]`) is short and runs in O(n) time, but it
     allocates O(n) extra memory to store the cleaned and reversed copies.
   - Two Pointers checks the string in place using O(1) extra space.

3. THE THEORY / TOOL: Two Pointers (Opposite Ends)
   - Place one pointer at the start (`left = 0`) and one at the end
     (`right = len(s) - 1`).
   - While `left < right`, walk both pointers toward the center:
     1. Skip non-alphanumeric characters on the left using `s[left].isalnum()`.
     2. Skip non-alphanumeric characters on the right using `s[right].isalnum()`.
     3. Compare `s[left].lower()` and `s[right].lower()`.
        - If they don't match, return `False` immediately.
        - If they match, move both pointers inward (`left += 1`, `right -= 1`).
   - If the pointers meet or cross without a mismatch, return `True`.

4. PSEUDOCODE (STEP-BY-STEP LOGIC)
   1. Set `left = 0` and `right = len(s) - 1`.
   2. While `left < right`:
      - While `left < right` and `not s[left].isalnum()`:
        - `left += 1`
      - While `left < right` and `not s[right].isalnum()`:
        - `right -= 1`
      - If `s[left].lower() != s[right].lower()`:
        - Return `False`
      - `left += 1`
      - `right -= 1`
   3. Return `True`.

5. TIME & SPACE COMPLEXITY
   - Time:  O(n)
            Each pointer only moves inward from its end toward the middle, so
            every character in `s` is inspected at most once.
   - Space: O(1)
            No cleaned or reversed copy of the string is created—just two
            integer pointers (`left` and `right`).

6. WORKED TRACE: s = "A man, a plan, a canal: Panama"
   Start: left = 0 ('A'), right = 29 ('a')
   - Compare 'a' vs 'a' -> match! left = 1, right = 28
   - left skips ' ' -> left = 2 ('m'); right is 'm'
   - Compare 'm' vs 'm' -> match! left = 3, right = 27
   - Compare 'a' vs 'a' -> match! left = 4, right = 26
   - Compare 'n' vs 'n' -> match! left = 5, right = 25
   - left skips ',', ' ' -> left = 7 ('a'); right is 'a'
   ...
   - Pointers continue skipping non-alphanumeric characters and matching
     mirrored letters until `left >= right`.
   - Loop ends with no mismatch -> Return True

   Edge case trace: s = "0P"
   - left = 0 ('0'), right = 1 ('P')
   - Both are alphanumeric (`isalnum()` is True for digits and letters).
   - Compare '0' vs 'p' -> mismatch! Return False

7. PYTHON PITFALLS TO AVOID
   - Capitalizing `Return False` / `Return True`. Python is case-sensitive and
     requires lowercase `return`.
   - Indenting `left += 1` and `right -= 1` inside the `if` block after
     `return False`. They become unreachable code; unindent them to align with
     the `if` statement.
   - Putting `return True` inside the `while left < right:` loop. That exits
     early after checking only the first pair of characters instead of the
     whole string.
   - Forgetting `left < right` inside the inner `while` loops. On a string of
     only spaces or punctuation, the pointers can run past each other and cause
     an `IndexError`.
   - Using `while left <= right:` instead of `<`. At `left == right`, both
     pointers sit on the exact same middle character, which is a wasted check.

8. ONE-SENTENCE RULE TO REMEMBER
   "Walk `left` and `right` inward, skipping non-alphanumeric characters with
    `left < right` guards, and return `False` on the first lowercased mismatch."
===============================================================================
"""


def isPalindrome(s):
    # To self-test: delete everything inside this function and rewrite from scratch.
    left = 0
    right = len(s) - 1

    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


if __name__ == "__main__":
    test_cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("", True),
        ("0P", False),
        ("racecar", True),
        (".,!@#", True),
    ]

    for s, expected in test_cases:
        result = isPalindrome(s)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] s={s!r} -> got {result}, expected {expected}")