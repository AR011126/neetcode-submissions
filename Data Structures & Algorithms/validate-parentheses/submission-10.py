class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False
        #This is a clear case of using a stack, last in = first out

        stack = []
        closed_to_open = {')' : '(', ']' : '[', '}' : '{'}

        for c in s:
            if c in closed_to_open:
                if stack and stack[-1] == closed_to_open[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        return len(stack) == 0