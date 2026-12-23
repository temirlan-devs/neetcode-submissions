class FreqStack:

    def __init__(self):
        self.freqMap = {} # O(n), where n is the number of unique elements
        self.groupMap = {} # O(m), where m is the number of eleemnts overall
        self.maxFreq = 0
        

    def push(self, val: int) -> None:
        freq = self.freqMap.get(val, 0) + 1
        self.freqMap[val] = freq
        if freq > self.maxFreq:
            self.maxFreq = freq
            self.groupMap[freq] = []
        self.groupMap[freq].append(val)


    def pop(self) -> int:
        val = self.groupMap[self.maxFreq].pop()
        if len(self.groupMap[self.maxFreq]) == 0:
            del self.groupMap[self.maxFreq]
            self.maxFreq -= 1
        self.freqMap[val] -= 1
        if self.freqMap[val] == 0:
            del self.freqMap[val]

        return val
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()