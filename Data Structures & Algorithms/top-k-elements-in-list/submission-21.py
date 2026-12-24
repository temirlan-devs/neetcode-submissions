class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freqmap = {}
        freqarr = [[] for _  in range(len(nums) + 1) ]

        for n in nums:
            freqmap[n] = 1 + freqmap.get(n, 0)

        for key, value in freqmap.items():
            freqarr[value].append(key)

        res = []
        for i in range(len(nums), 0, -1):
            for n in freqarr[i]:
                res.append(n)
                k -= 1
                if k == 0:
                    return res



        