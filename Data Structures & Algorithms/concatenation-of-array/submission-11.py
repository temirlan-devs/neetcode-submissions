class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        ans = []

        for i in range(2 * n):
            if i >= n:
                i = i - n
            ans.append(nums[i])

        return ans