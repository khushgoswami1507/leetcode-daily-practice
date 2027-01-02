# LeetCode 977 - Squares of a Sorted Array
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        x = [x * x for x in nums]
        return sorted(x)