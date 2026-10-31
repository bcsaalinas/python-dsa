# leetcode link: https://leetcode.com/problems/is-subsequence/description/
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0
        if s == "":
            return True
        if len(s) > len(t):
            return False
        for char in t:
            if char == s[i]:
                i += 1
                if i == len(s):
                    return True
        return False


s = Solution()
print(s.isSubsequence("aec", "abcde"))
