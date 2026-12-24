# LeetCode 169 - Majority Element

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        dict = {}
        for i in nums:
            if i in dict:
                dict[i] += 1
            else:
                dict[i] = 1

        return max(dict, key=dict.get)