class Solution:
    def decodeString(self, s: str) -> str:
        
        string_stack = []
        length_stack = []
        k = 0
        cur = ""

        for c in s:

            if c.isdigit():
                k = k * 10 + int(c)
            
            elif c == '[':
                string_stack.append(cur)
                length_stack.append(k)
                cur = ""
                k = 0

            elif c == ']':
                temp = list(string_stack.pop())
                length = length_stack.pop()
                for i in range(length):
                    temp.append(cur)
                cur = "".join(temp)
                
            else:
                cur += c

        return cur