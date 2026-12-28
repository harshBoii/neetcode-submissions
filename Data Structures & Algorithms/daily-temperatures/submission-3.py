class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        pending_stack = []
        op_arr = [0]*len(temperatures)
        for i in range(len(temperatures)):
            waiting_days=0
            if not pending_stack :
                pending_stack.append(i)
            else:
                while pending_stack and temperatures[pending_stack[-1]]<temperatures[i]:
                    idx=pending_stack.pop()
                    waiting_days=i-idx
                    op_arr[idx]=(waiting_days)
                pending_stack.append(i)
        return op_arr
                    
            
            





                


                


        