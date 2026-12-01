class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        hashmap = defaultdict(int)

        for n in nums:
            hashmap[n] += 1

            if len(hashmap) > 2:
                tempmap = defaultdict(int)
                for k, v in hashmap.items():
                    if v > 1:
                        tempmap[k] = v - 1
                hashmap = tempmap
            
        res = []
        
        for k, v in hashmap.items():
            if nums.count(k) > len(nums) // 3:
                res.append(k)

        return res