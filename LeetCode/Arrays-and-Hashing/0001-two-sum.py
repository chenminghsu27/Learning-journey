# LeetCode 0001 - Two Sum
# Date: 2026-12-24


# Approach 1: Brute Force
# Time: O(n^2)
# Space: O(1)

class BruteForce:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]


# Approach 2: Hash Map
# Time: O(n) on average
# Space: O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, num in enumerate(nums):
            need = target - num

            if need in seen:
                return [seen[need], i]

            seen[num] = i