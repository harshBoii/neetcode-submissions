class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        pending_temp_stack=[]
        op_arr = [0]*(len(temperatures))

        for i in range(len(temperatures)):
            if not pending_temp_stack:
                pending_temp_stack.append(i)
            else:
                curr_temp=temperatures[i]
                while pending_temp_stack and temperatures[pending_temp_stack[-1]]<curr_temp:
                    closest_smaller_element_idx=pending_temp_stack.pop()
                    op_arr[closest_smaller_element_idx]=i-closest_smaller_element_idx
                pending_temp_stack.append(i)
        
        return op_arr


            
            





                


                


        