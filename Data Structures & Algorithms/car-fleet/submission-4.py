class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack=[]
        slowest_car_time=0
        for pos,spd in sorted(zip(position,speed),reverse=True):
            time_taken=(target-pos)/spd
            if not stack or stack[-1]<time_taken:
                stack.append(time_taken)
        return len(stack)
