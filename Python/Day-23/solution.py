# LeetCode 387 - First Unique Character in a String
class Solution:
    def firstUniqChar(self, s: str) -> int:
        d1 = {}

        for i in s:
            if i in d1:
                d1[i] += 1
            else:
                d1[i] = 1

        for index, char in enumerate(s):
            if d1[char] == 1:
                return index

        return -1