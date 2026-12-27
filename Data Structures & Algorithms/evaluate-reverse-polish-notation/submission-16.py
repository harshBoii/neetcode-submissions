import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numbers=[]
        ops={
            "+":operator.add,
            "-":operator.sub,
            "*":operator.mul,
            "/":lambda a,b : int(a/b)
        }
        for i in tokens:
            if i.strip("-").isdigit():
                numbers.append(int(i))
            else:
                total=0
                num_1=numbers.pop()
                num_2=numbers.pop()
                # if i == "+" :
                #     total=num_2+num_1
                # if i == "-" :
                #     total=num_2-num_1
                # if i == "*" :
                #     total=num_2*num_1
                # if i == "/" :
                #     total=int(num_2 / num_1)
                total=ops[i](num_2,num_1)
                numbers.append(total)    
        return numbers[-1]    