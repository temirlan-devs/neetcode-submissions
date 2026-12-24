class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        count = {}

        for n in nums:

            count[n] = 1 + count.get(n, 0)

            if len(count) > 2:
                tempcount = {}
                for key, value in count.items():
                    if value > 1:
                        tempcount[key] = value - 1
                count = tempcount

        res = []
        
        for key, value in count.items():
            
            count = 0
            for n in nums:
                if n == key:
                    count += 1

            if count > len(nums) // 3:
               res.append(key)

        return res 
