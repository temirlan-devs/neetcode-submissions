class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        hashmap = {}

        for n in nums:

            hashmap[n] = 1 + hashmap.get(n, 0)

            if len(hashmap) > 2:

                tempmap = {}
                for k, v in hashmap.items():
                    if v > 1:
                        tempmap[k] = v - 1
                hashmap = tempmap

            
        res = []

        print(hashmap)

        for k, v in hashmap.items():
            count = 0
            for n in nums:
                if n == k:
                    count += 1
            if count > len(nums) // 3:
                res.append(k)

        return res
            
                
                    