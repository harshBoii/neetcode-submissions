class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left=[1]*len(nums)
        # right=[1]*len(nums)
        op_arr=[1]*len(nums)
        right_product=1
        for i in range(1,len(nums)):
            left[i]=left[i-1]*nums[i-1]

        for i in range(len(nums)-1,-1,-1):
            # right[i]=right[i+1]*nums[i+1]
            op_arr[i]=left[i]*right_product
            right_product=right_product*nums[i]
        
        # for i in range (0,len(nums)):
        #     op_arr[i]=left[i]*right[i]
        return op_arr

