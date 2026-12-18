"""
===============================================================================
LeetCode 49 — Group Anagrams (Medium)
Pattern: HashMap / Dictionary (canonical sorted key for grouping)
===============================================================================

1. PLAIN-ENGLISH PROBLEM
   Given a list of strings (`strs`), group all words that are anagrams of each
   other (exact same letters, exact same counts, any order) into separate lists,
   and return a list containing all those groups.
   The order of the groups — and the order of words inside each group — does
   not matter.

   Real-world analogy:
   Imagine someone dumps a bag of scrambled Scrabble word tiles onto a table.
   You sort them into piles so every word made from the exact same tiles lands
   in the same pile.

   Example:
   strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
   -> [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

2. WHY NOT THE SLOW WAY (BRUTE FORCE)?
   - Comparing every word against every other word and checking if their
     letters match takes pairwise comparisons across the whole list.
   - As `strs` grows, doing that repeated letter-by-letter checking gets slow.
   - Instead of comparing words to EACH OTHER, give every anagram the exact
     same "label" (canonical signature) so matching words automatically fall
     into the same bucket in a single pass.

3. THE THEORY / TOOL: `dict` + Sorted String Signature
   - If you sort the letters of any anagram alphabetically, they produce the
     exact same string:
       "eat" -> "aet"
       "tea" -> "aet"
       "ate" -> "aet"
   - In Python, `sorted("eat")` returns a LIST `['a', 'e', 't']`. Lists are
     mutable and cannot be dictionary keys (`TypeError: unhashable type: 'list'`).
   - Use `"".join(sorted(word))` to glue the sorted characters back into a
     string key (`"aet"`).
   - Map each key to a list of the original words:
       {"aet": ["eat", "tea", "ate"], "ant": ["tan", "nat"], "abt": ["bat"]}

4. PSEUDOCODE (STEP-BY-STEP LOGIC)
   1. Create an empty dictionary `groups = {}`.
   2. Loop through each `word` in `strs`:
      - Sort the letters of `word` into a string `key = "".join(sorted(word))`.
      - If `key` is not in `groups`, set `groups[key] = []`.
      - Append the original `word` to `groups[key]`.
   3. After the loop finishes, return `list(groups.values())`.

5. TIME & SPACE COMPLEXITY
   - Time:  O(n * k log k)
            where `n` is the number of words in `strs` and `k` is the maximum
            length of a single word. We visit all `n` words once, and sorting
            a word of length `k` takes O(k log k). Dictionary lookup and
            `.append()` are O(1).
   - Space: O(n * k)
            In the worst case, we store every word and its sorted key inside
            `groups`.

6. WORKED TRACE: strs = ["tab", "bat", "arc", "tab", "car", "a"]
   - Start: groups = {}
   - "tab" -> key = "abt" -> not in groups -> groups["abt"] = []
     -> append "tab" -> groups = {"abt": ["tab"]}
   - "bat" -> key = "abt" -> already in groups
     -> append "bat" -> groups = {"abt": ["tab", "bat"]}
   - "arc" -> key = "acr" -> not in groups -> groups["acr"] = []
     -> append "arc" -> groups = {"abt": ["tab", "bat"], "acr": ["arc"]}
   - "tab" -> key = "abt" -> already in groups (duplicate word is preserved!)
     -> append "tab" -> groups = {"abt": ["tab", "bat", "tab"], "acr": ["arc"]}
   - "car" -> key = "acr" -> already in groups
     -> append "car" -> groups = {"abt": ["tab", "bat", "tab"], "acr": ["arc", "car"]}
   - "a"   -> key = "a"   -> not in groups -> groups["a"] = []
     -> append "a"   -> groups = {"abt": ["tab", "bat", "tab"], "acr": ["arc", "car"], "a": ["a"]}
   - Return: list(groups.values())
     -> [["tab", "bat", "tab"], ["arc", "car"], ["a"]]

7. PYTHON PITFALLS TO AVOID
   - Use `"".join(sorted(word))`, NOT `sorted(word)`, as the dictionary key
     (a list cannot be a dict key).
   - Use `groups[key].append(word)`, NOT `groups[key] = word` (assigning
     overwrites the list with a single string).
   - Keep `return list(groups.values())` OUTSIDE the `for` loop (unindented),
     otherwise it returns after the very first word.
   - `list(groups.values())` already returns a 2D list of lists:
     `[["a", "b"], ["c"]]` — don't wrap an extra `[]` around it.
   - Single words and duplicate words both belong in their own bucket/list.

8. ONE-SENTENCE RULE TO REMEMBER
   "When you need to group rearranged items together, transform each item into
    a shared canonical key (like `"".join(sorted(word))`) and append the
    original item to `groups[key]`."
===============================================================================
"""


def groupAnagrams(strs):
    # To self-test: delete everything inside this function and rewrite from scratch.
    groups = {}
    for word in strs:
        key = "".join(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())


def normalize(groups):
    """Sort inner lists and outer list so test checks ignore group ordering."""
    return sorted(sorted(group) for group in groups)


if __name__ == "__main__":
    test_cases = [
        (
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]],
        ),
        (
            ["cat", "act", "dog"],
            [["cat", "act"], ["dog"]],
        ),
        (
            ["tab", "bat", "arc", "tab", "car", "a"],
            [["tab", "bat", "tab"], ["arc", "car"], ["a"]],
        ),
        (
            [""],
            [[""]],
        ),
        (
            ["a"],
            [["a"]],
        ),
        (
            [],
            [],
        ),
    ]

    for strs, expected in test_cases:
        result = groupAnagrams(strs)
        status = "PASS" if normalize(result) == normalize(expected) else "FAIL"
        print(f"[{status}] strs={strs} -> got {result}, expected {expected}")

