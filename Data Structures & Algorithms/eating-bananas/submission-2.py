class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left=1
        max_bananas=max(piles)
        min_speed=max_bananas
        right=max_bananas
        while right>left:
            middle=(right+left)//2
            speed=middle
            time=0
            for pile in piles:
                time+=pile//speed
                if pile%speed !=0:
                    time+=1
            if speed<min_speed:
                if time <= h:
                    min_speed=speed
                    right=middle
                else:
                    left=middle+1
        return min_speed

        
        