class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets=0
        slowest_car_time=0.0

        for pos,spd in sorted(zip(position,speed),reverse=True):
            time_taken=(target-pos)/spd
            if time_taken > slowest_car_time:
                fleets+=1
                slowest_car_time = time_taken
        return fleets
