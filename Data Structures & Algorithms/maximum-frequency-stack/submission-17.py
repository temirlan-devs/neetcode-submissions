class FreqStack:

    def __init__(self):
        self.numsmap = {}
        self.stackmap = {}
        self.maxFreq = 0
        

    def push(self, val: int) -> None:
        freq = self.numsmap.get(val, 0) + 1
        self.numsmap[val] = freq
        if freq > self.maxFreq:
            self.maxFreq = freq
            self.stackmap[freq] = []
        self.stackmap[freq].append(val)


    def pop(self) -> int:
        val = self.stackmap[self.maxFreq].pop()
        if len(self.stackmap[self.maxFreq]) == 0:
            del self.stackmap[self.maxFreq]
            self.maxFreq -= 1
        self.numsmap[val] -= 1
        if self.numsmap[val] == 0:
            del self.numsmap[val]

        return val
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()