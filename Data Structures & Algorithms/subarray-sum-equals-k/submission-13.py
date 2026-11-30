class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        map = {}
        map[0] = 1

        res = 0
        cur = 0
        for n in nums:
            cur += n
            if cur - k in map:
                res += map[cur - k]
            map[cur] = map.get(cur, 0) + 1
        
        return res