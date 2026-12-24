class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_val=0
        left=0
        right=len(heights)-1
        while right>left :
            curr_val = (right-left)*min(heights[left],heights[right])
            if curr_val > max_val:
                max_val=curr_val
            if heights[left]>heights[right]:
                right-=1
            elif heights[left]<=heights[right]:
                left+=1
        return max_val
        