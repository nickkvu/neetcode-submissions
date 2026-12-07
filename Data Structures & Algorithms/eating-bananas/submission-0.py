class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_rate = float('inf')
        while l <= r :
            mid = (l + r) // 2
            hours = sum((x + mid - 1) // mid for x in piles)
            if hours > h :
                l = mid + 1
            elif hours <= h :
                min_rate = mid
                r = mid - 1
        return min_rate