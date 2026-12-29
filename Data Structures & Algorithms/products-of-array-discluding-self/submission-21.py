class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        output = []

        total = 1

        for num in nums:
            output.append(total)
            total *= num

        postfix = 1

        for i in range(len(nums) - 1, -1, -1):
            output[i] = output[i] * postfix
            postfix *= nums[i]

        return output

