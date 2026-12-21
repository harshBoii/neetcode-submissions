class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # number_set=set(nums)
        for i in range(0,len(nums)):
            num_list=nums.copy()
            current=num_list[i]
            required=target-current
            num_list.pop(i)
            number_set=set(num_list)
            if required not in number_set:
                continue
            else:
                nums.pop(i)
                op_arr=[i,nums.index(required)+1]
                return op_arr


        