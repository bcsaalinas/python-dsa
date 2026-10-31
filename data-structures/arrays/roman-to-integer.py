#leetcode link: https://leetcode.com/problems/roman-to-integer/

class Solution:
    def romanToInt(self, s: str) -> int: # expected to recieve a string and return an integer
        numbers = {"I": 1, "V" : 5, "X" : 10 , "L" : 50, "C" : 100 , "D" : 500, "M" : 1000}
        sum = 0
        i = 0
        n = len(s)

        while i < n:
            if i+1 < n and numbers[s[i]] < numbers[s[i+1]]:
                sum += numbers[s[i+1]] - numbers[s[i]]
                i += 2
            else:
                sum += numbers[s[i]]
                i += 1
        return sum







s = Solution()
print(s.romanToInt("III"))
