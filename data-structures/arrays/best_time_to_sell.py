from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if (len(prices)) <= 1:
            return 0
        min_num = (min(prices), prices.index(min(prices)))
        print(min_num)

        max = 0
        for num in prices[min_num[1] :]:
            if num > max and num > min_num[0]:
                max = num
        if max == 0:
            return 0
        else:
            return max - min_num[0]


s = Solution()
print(s.maxProfit([2, 4, 1]))
