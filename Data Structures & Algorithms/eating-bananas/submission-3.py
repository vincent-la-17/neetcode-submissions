class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #binary search on the times
        #total time to eat banana in each pile is math.ceil(pile/mid)
        left = 1
        right = max(piles)
        res = right
        while (left <= right):
            time = 0
            mid = (left+right) // 2 #current speed to test
            for pile in piles:
                time += math.ceil(pile/mid) #total time to eat all
            if time <= h:
                res = mid #if time is valid, search left half to find smaller speed
                right = mid -1
            else:
                left = mid + 1
        return res