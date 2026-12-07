class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        bracket_tg = {'}':'{',
        ']':'[',
        ')':'('
        }

        for bracket in s:
    
            if bracket in bracket_tg:
                if not stack:
                    return False
                if stack[-1] == bracket_tg[bracket]:
                    stack.pop()
                elif stack[-1] != bracket_tg[bracket]:
                    return False
                continue
            stack.append(bracket)


        if len(stack) == 0:
            return True
        
        return False




        