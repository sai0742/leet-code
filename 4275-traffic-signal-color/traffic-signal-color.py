class Solution:
    def trafficSignal(self, timer: int) -> str:
        
        light = ["Green","Orange","Red","Invalid"]

        if timer == 0:
            return light[0]
        elif timer == 30:
            return light[1]
        elif timer <= 90 and timer > 30:
            return light[2]
        else:
            return light[3]