class Solution:
    def trap(self, height: List[int]) -> int:
        total=0
        max_left=0
        max_right=height[len(height)-1]
        water_captured=0
        right_max_list=[0]*len(height)
        for i in range (len(height)-2,-1,-1):
            max_right=max(max_right,height[i])
            right_max_list[i]=max_right
        for i in range(len(height)):
            if height[i] > max_left:
                max_left=height[i]
            water_captured+=max(0,min(max_left,right_max_list[i])-height[i])

        return water_captured
        