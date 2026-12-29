# LeetCode 344: Reverse String

class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        a=0
        b=len(s)-1
        for i in range(0,len(s)//2):
            s[a],s[b]=s[b],s[a]
            a+=1
            b-=1