class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        sumdict = {0: 1}
        
        cur = 0
        res = 0
        for n in nums:
            cur += n
            diff = cur - k
            if diff in sumdict:
                res += sumdict[diff]
            sumdict[cur] = 1 + sumdict.get(cur, 0)

        return res