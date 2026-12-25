class Solution:
    def isValid(self, s: str) -> bool:
        key_val={'(':')', '{': '}', '[' : ']'}
        stack=[]
        for i in s:
            if i in key_val:
                stack.append(key_val[i])
            else:
                if len(stack)<1:
                    return False
                if i!=stack.pop():
                    return False
                                    
        return len(stack)==0