
# 242. Valid Anagram

- Date: 2026-12-28
- Difficulty: Easy
- Status: Accepted (56/56)
- Runtime: 9 ms
- Memory: 19.41 MB

## What I Learned

### 1. Dictionary Frequency Counting

- Sets only store unique elements, not frequencies.
- Dictionaries store characters and their frequencies.
- Dictionary equality ignores insertion order.

```python
count[char] = count.get(char, 0) + 1
```

### 2. Single Dictionary Optimization

- Increment frequencies for characters in `s`.
- Decrement frequencies for characters in `t`.
- Return False immediately if a frequency becomes negative.
- Equal string lengths guarantee that all remaining
  frequencies are zero if none become negative.

### 3. Time Complexity

- Sequential loops: O(n + n) = O(n).
- Nested loops: O(n × n) = O(n²).
- Big O ignores constant factors.

### 4. Auxiliary Space Complexity

- Measures additional memory excluding the input.
- Depends on stored data, not the number of containers.
- A dictionary with n distinct keys requires O(n).
- A dictionary limited to 26 letters requires O(1).
- O(1) means constant space, not one element.

## Mistakes to Avoid

- Using get() as an assignment target.
- Forgetting to update renamed variables.
- Confusing sequential loops with nested loops.
- Writing O(2n) instead of O(n).
- Assuming one dictionary always requires O(1) space.

## Review Schedule

- [ ] 2026-12-29
- [ ] 2026-12-31
- [ ] 2027-01-04
