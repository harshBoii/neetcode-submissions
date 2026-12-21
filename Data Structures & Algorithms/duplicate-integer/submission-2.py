class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        list_1=set()
        for i in nums:
            if i not in list_1:
                list_1.add(i)
            else:
                return True
        return False



        