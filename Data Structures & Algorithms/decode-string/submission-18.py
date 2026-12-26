class Solution:
    def decodeString(self, s: str) -> str:
        
        string_stack = []
        count_stack = []
        k = 0
        cur = []

        for c in s:

            if c.isdigit():
                k = k * 10 + int(c)

            elif c == '[':
                string_stack.append(cur)
                count_stack.append(k)
                cur = []
                k = 0

            elif c == ']':
                tmp = cur
                cur = string_stack.pop()
                count = count_stack.pop()

                str_list_to_add = tmp * count
                cur.extend(str_list_to_add)
            
            else:
                cur.append(c)

        return "".join(cur)
