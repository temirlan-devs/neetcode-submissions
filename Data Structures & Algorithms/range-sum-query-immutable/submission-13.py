class NumArray:

    # 1, 2, 3, 4
    # 0, 1, 3, 6, 10

    def __init__(self, nums: List[int]):
        self.prefix = [0]
        total = 0
        for n in nums:
            total += n
            self.prefix.append(total)



    def sumRange(self, left: int, right: int) -> int:
        rightVal = self.prefix[right + 1]
        leftVal = self.prefix[left]
        return rightVal - leftVal


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)