class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        n = len(nums)


        for i in range(n * 2):
            index = i
            if i >= n:
                index = i - n
            ans.append(nums[index])

        return ans