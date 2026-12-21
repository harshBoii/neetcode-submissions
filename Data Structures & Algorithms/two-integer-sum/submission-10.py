class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        for i in range(0,len(nums)):
            current=nums[i]
            required=target-current

            if required in dic:
                return [dic[required],i]
            else:
                dic[nums[i]]=i


        