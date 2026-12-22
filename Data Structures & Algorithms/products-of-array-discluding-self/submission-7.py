class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # left=[1]*len(nums)
        # right=[1]*len(nums)
        op_arr=[1]*len(nums)
        left_product=1
        right_product=1
        for i in range(0,len(nums)):
            op_arr[i]=left_product
            left_product*=nums[i]

        for i in range(len(nums)-1,-1,-1):
            op_arr[i]*=right_product
            right_product=right_product*nums[i]
        
        return op_arr

