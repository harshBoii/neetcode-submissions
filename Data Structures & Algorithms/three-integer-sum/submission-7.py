class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        op_arr=[]
        nums.sort()

        for i in range(len(nums)):
            left=i+1
            right=len(nums)-1
            
            if i>0 and nums[i] == nums [i-1]:
                continue
            
            while left<right:
                total=nums[left]+nums[right]+nums[i]
                if total == 0:
                    op_arr.append([nums[left],nums[right],nums[i]])
                    left+=1
                    right-=1
                    while left<right and nums[left]==nums[left-1]:
                        left+=1
                    while left<right and len(nums)-2>=right and nums[right]==nums[right+1]:
                        right-=1


                
                elif total>0:
                    right-=1
                elif total<0:
                    left+=1
                
        return op_arr



