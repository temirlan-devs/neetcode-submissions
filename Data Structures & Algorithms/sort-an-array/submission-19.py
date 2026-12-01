class Solution:


    def sortArray(self, nums: List[int]) -> List[int]:
        self.nums = nums

        self.sort(0, len(nums) - 1)

        return self.nums

    def sort(self, l: int, r: int) -> None:
        if l >= r:
            return None

        m = (l + r) // 2

        self.sort(l, m)
        self.sort(m + 1, r)

        self.merge(l, m, r)


    def merge(self, l: int, m: int, r: int) -> None:
        
        i = l
        j = m + 1

        temp = []

        while i <= m and j <= r:
            if self.nums[i] < self.nums[j]:
                temp.append(self.nums[i])
                i += 1
            else:
                temp.append(self.nums[j])
                j += 1

        while i <= m:
            temp.append(self.nums[i])
            i += 1

        while j <= r:
            temp.append(self.nums[j])
            j += 1

        for t in range(l, r + 1):
            self.nums[t] = temp[t - l]

        

            