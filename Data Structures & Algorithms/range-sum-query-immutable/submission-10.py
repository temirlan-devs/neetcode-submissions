class NumArray:

    def __init__(self, nums: List[int]):
        self.prefix = []
        total = 0
        self.prefix.append(0)
        for n in nums:
            total += n
            self.prefix.append(total)
        

    def sumRange(self, left: int, right: int) -> int:
        res = self.prefix[right + 1] - self.prefix[left]
        return res


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)