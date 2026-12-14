class Solution:
    def clearDigits(self, s: str) -> str:
        
        digits = ["0","1","2","3","4","5","6","7","8","9"]
        stack = []

        for i in s:
            if stack and i in digits:
                stack.pop()
            else:
                stack.append(i)
        
        return "".join(stack)