# 0049 — Group Anagrams

- Date: 2026-12-29
- Difficulty: Medium
- Topic: Arrays & Hashing
- Problem: [https://leetcode.com/problems/group-anagrams/](https://leetcode.com/problems/group-anagrams/)

## Performance

| **Metric** | **Sorting** | **Frequency Counting** |
| --- | --- | --- |
| Average Time (Upper Bound) | O(nk log k) | O(n(k + 26)) |
| Worst Case Space | O(nk) | O(n) |
| Runtime | 9 ms | 15 ms |
| Runtime Beats | 99.53% | 43.08% |
| Memory | 21.69 MB | 24.11 MB |
| Memory Beats | 96.13% | 7.30% |
| Test Cases Passed | 130/130 | 130/130 |

- n: Number of strings.
- k: Maximum length of a string.

## What I Learned

### Canonical Key

- Anagrams contain the same characters with the same frequencies.
- Sorting anagrams produces the same canonical key.
- `"".join(sorted(word))` converts a sorted list into a string.
- Character frequencies can also be used as a canonical key.

### Dictionary of Lists

- A dictionary can store lists as values.
- Initialize a new group using `groups[key] = []`.
- Add the original word using `groups[key].append(word)`.
- `list(groups.values())` returns all grouped lists.

### List vs Tuple

- A list is mutable and unhashable.
- A tuple is immutable.
- A tuple can be a dictionary key if all its elements are hashable.
- `tuple(count)` converts a frequency list into a hashable key.

### Character Mapping

- `ord()` returns the Unicode code point of a character.
- `ord(char) - ord("a")` maps lowercase letters to indices 0–25.
- `[0] * 26` initializes a fixed-size frequency list.
- `count[index] += 1` updates the character frequency.

## Mistakes and Debugging

### Mistake 1: Treating a Dictionary as a List

- Problem: I attempted to use `groups.append()`.
- Why: A dictionary does not support the append method.
- Solution: Use `groups[key].append(word)`.

### Mistake 2: Incorrect Key Membership Check

- Problem: I used `if groups[key] not in groups`.
- Why: Accessing a nonexistent key can raise a KeyError.
- Solution: Use `if key not in groups`.

### Mistake 3: Incorrect Value Initialization

- Problem: I initialized `groups[key]` with a string.
- Why: Each group needs to store multiple words.
- Solution: Initialize each group with an empty list.


### Improvement 1: Replace Sorting with Frequency Counting

- Problem: Sorting requires O(k log k) time per string in the worst case.
- Solution: Count character frequencies using a fixed-size list and convert it into a tuple.
- Trade-off: Better asymptotic complexity but higher measured runtime and memory usage in this submission.

## Key Takeaway

- Use canonical keys to group equivalent elements.
- Choose mutable structures for updating data and hashable structures for dictionary keys.
- Fixed-size frequency arrays can eliminate unnecessary sorting.
- Big O describes growth rates, not exact execution times.
- Evaluate algorithms using both theoretical complexity and practical performance.
