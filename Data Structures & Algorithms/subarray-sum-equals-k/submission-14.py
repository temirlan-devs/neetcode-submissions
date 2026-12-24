class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        subarraymap = {0: 1}

        cur = 0
        ans = 0
        for n in nums:
            cur += n
            diff = cur - k
            if diff in subarraymap:
                ans += subarraymap[diff]
            subarraymap[cur] = 1 + subarraymap.get(cur, 0)

        return ans




            

        