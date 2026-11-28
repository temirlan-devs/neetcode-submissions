class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        

        l, r = max(nums), sum(nums)

        def canSplit(m: int):
            counter = 1
            total = 0
            for n in nums:
                total += n
                if total > m:
                    counter += 1
                    if counter > k:
                        return False
                    total = n
            return True

        while l <= r:
            m = l + (r - l) // 2

            if canSplit(m):
                r = m - 1
            else:
                l = m + 1

        return l