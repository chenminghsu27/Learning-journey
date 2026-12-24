# 0217 — Contains Duplicate

- Date: 2026-12-24
- Difficulty: Easy
- Topic: Arrays & Hashing
- Problem: https://leetcode.com/problems/contains-duplicate/

## Performance

| Metric | Dictionary | Hash Set | One-line Solution |
|---|---|---|---|
| Average Time | O(n) | O(n) | O(n) |
| Best Case Time | O(1) | O(1) | O(n) average |
| Worst Case Space | O(n) | O(n) | O(n) |
| Early Return | Yes | Yes | No |

## What I Learned

### Set
- A set stores unique elements.
- Create an empty set using `set()`.
- Add an element using `seen.add(num)`.
- Check membership using `num in seen`.
- Membership checking takes O(1) time on average.
- An empty `{}` creates a dictionary, not a set.

### Dictionary vs Set
- A dictionary stores key-value pairs.
- A set stores unique elements without associated values.
- Contains Duplicate does not require indices, so a set is more appropriate.

### Early Return
- Return True immediately when a duplicate is found.
- Return False after checking all elements.
- Early return avoids unnecessary iterations.

### Pythonic Solution
- `set(nums)` removes duplicate elements.
- Compare the length of the original list with the length of the set.
- A comparison expression already returns a boolean.

## Mistakes and Debugging

### Mistake 1: Unreachable Code
- Problem: I placed `flag = True` and `break` after `return True`.
- Why: I forgot that return immediately exits the function.
- Solution: Remove the unreachable statements.


### Improvement 1: Unnecessary Index
- Problem: I used enumerate() and stored indices in a dictionary.
- Solution: Iterate directly over nums and use a set.


## Key Takeaway

- Choose a data structure based on what information is needed.
- Use a dictionary when key-value relationships are required.
- Use a set when only membership or uniqueness matters.
- Early return can reduce unnecessary computation.

## Review Schedule

- [ ] 2026-12-25
- [ ] 2026-12-27
- [ ] 2026-12-31
