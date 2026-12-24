## What I Learned

### Dictionary
- A dictionary stores data as key-value pairs.
- Example:

```python
seen = {}
seen[4] = 3
# seen = {4: 3}
```

- `in` checks whether a key exists in the dictionary.

### Hash Map
- Python dictionaries use hash tables.
- Looking up a key takes O(1) time on average.
- In Two Sum, the number is the key and its index is the value.


### enumerate()
- Gets both the index and value at the same time.

```python
for i, num in enumerate(nums):
```

## Mistakes and Debugging

### Mistake 1: print() instead of return()
- Problem: print() displays the answer but does not return it.
- Solution: Use return [i, j] instead.


## Key Takeaway

- Choosing the right data structure can improve performance.
- A Hash Map reduces the average time complexity from O(n²) to O(n).
