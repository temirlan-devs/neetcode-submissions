class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        seen = set(nums) # O(n) - time/space, where n is the number of items in nums
        ans = 0

        # O(n) - time
        for n in seen:

            if n - 1 not in seen:
                length = 1

                # O(n) overall for all for loop iterations
                while n + length in seen:
                    length += 1

                ans = max(ans, length)

        return ans