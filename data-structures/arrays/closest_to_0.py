#leetcode link https://leetcode.com/problems/find-closest-number-to-zero/description/
from typing import List
class Solution:
     def findClosestNumber(self, nums: List[int]) -> int:
          best = 0
          for index, number in enumerate(nums):
               distance = abs(number)
               if index == 0:
                    previous = distance
                    best = number
                    continue
               elif distance < previous:
                    best = number
                    previous = distance
               elif distance == previous:
                    if number > best:
                         best = number
          return best





s = Solution()
print(s.findClosestNumber([-4,-2,1,4,8]))
