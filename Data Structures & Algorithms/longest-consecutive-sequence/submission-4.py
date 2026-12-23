class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_count=0
        num_set=set(nums)
        for number in num_set:
            if (number-1) in num_set:
                continue
            counter=1
            while (number+1) in num_set:
                counter+=1
                number+=1
            if counter >= max_count:
                max_count = counter
        return max_count