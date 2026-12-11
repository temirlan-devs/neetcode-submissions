class Solution:
    def calPoints(self, operations: List[str]) -> int:
        mystack = []
        total = 0
        for o in operations:

            if o == '+':
                mystack.append(mystack[-1] + mystack[-2])
                total += mystack[-1]

            elif o == 'D':
                mystack.append(2 * mystack[-1])
                total += mystack[-1]

            elif o == 'C':
                total -= mystack.pop()
            
            else:
                mystack.append(int(o))
                total += mystack[-1]

        return total
