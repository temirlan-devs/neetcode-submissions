class FreqStack:

    def __init__(self):
        self.groupmap = {}
        self.freqmap = {}
        self.maxfreq = 0

    def push(self, val: int) -> None:
        freq = self.freqmap.get(val, 0) + 1
        self.freqmap[val] = freq
        if freq > self.maxfreq:
            self.maxfreq = freq
            self.groupmap.setdefault(self.maxfreq, [])
        self.groupmap[freq].append(val)

    def pop(self) -> int:
        res = self.groupmap[self.maxfreq].pop()
        self.freqmap[res] -= 1
        if not self.groupmap[self.maxfreq]:
            self.maxfreq -= 1
        return res


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()