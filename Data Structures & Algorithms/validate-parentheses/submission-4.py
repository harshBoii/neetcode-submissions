class Solution:
    def isValid(self, s: str) -> bool:
        key_val={'(':')', '{': '}', '[' : ']'}
        stack=[]
        if len(s)%2 != 0:
            return False
        for i in s:
            if i in set(key_val.keys()):
                stack.append(i)
            else:
                if len(stack)<1:
                    return False
                if i==key_val[stack[-1]]:
                    stack.pop()
                    continue
                else:
                    return False
                
        if len(stack)>0:
            return False
        else:
            return True
        