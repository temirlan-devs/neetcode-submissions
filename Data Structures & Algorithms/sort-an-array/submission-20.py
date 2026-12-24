class Solution:


    def sortArray(self, nums: List[int]) -> List[int]:
        self.sort(nums, 0, len(nums) - 1)

        return nums
    
    def sort(self, nums: List[int], l: int, r: int):
        if l >= r: return

        m = (l + r) // 2

        self.sort(nums, l, m)
        self.sort(nums, m + 1, r)

        self.merge(nums, l, m, r)

    def merge(self, nums: List[int], l: int, m: int, r: int):

        temp = []

        i = l
        j = m + 1

        while i <= m and j <= r:
            if nums[i] < nums[j]:
                temp.append(nums[i])
                i += 1

            else:
                temp.append(nums[j])
                j += 1

        while i <= m:
            temp.append(nums[i])
            i += 1

        while j <= r:
            temp.append(nums[j])
            j += 1

        for i in range(l, r + 1):
            nums[i] = temp[i - l]

        