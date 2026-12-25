class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = {} # O(n) - space, where n is the number of items in nums

        # O(n) - time
        for n in nums:
            count[n] = 1 + count.get(n, 0)

        freq = [[] for _ in range(len(nums) + 1)] # O(n) - space

        # O(n) - time
        for num, cnt in count.items():
            freq[cnt].append(num)



        res = [] # O(k) - space. k <= n

        # O(n) - time
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res

# Time Complexity: O(n)
# Space Complexity : O(n)