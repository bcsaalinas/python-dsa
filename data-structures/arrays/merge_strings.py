# leetcode link: https://leetcode.com/problems/merge-strings-alternately/description/
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        m = min(len(word1), len(word2))
        new = []
        for i in range(m):
            new.append(word1[i])
            new.append(word2[i])
        new.append(word1[m:])
        new.append(word2[m:])
        return "".join(new)



