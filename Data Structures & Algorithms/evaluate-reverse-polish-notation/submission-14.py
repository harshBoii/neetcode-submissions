class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numbers=[]
        
        for i in tokens:
            if i.strip("-").isdigit():
                numbers.append(int(i))
            else:
                total=0
                num_1=numbers.pop()
                num_2=numbers.pop()
                if i == "+" :
                    total=num_2+num_1
                if i == "-" :
                    total=num_2-num_1
                if i == "*" :
                    total=num_2*num_1
                if i == "/" :
                    total = abs(num_2) // abs(num_1)
                    if (num_2 < 0) != (num_1 < 0):
                        total = -total
                numbers.append(total)    
        return numbers[-1]    