class TimeMap:

    def __init__(self):
        
        self.times = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        time = self.times.get(key,[])
        time.append([timestamp,value])

        self.times[key] = time


    def get(self, key: str, timestamp: int) -> str:
        

        times = self.times.get(key,[])
        if not times:
            return ""


        if times[-1][0] <= timestamp:
            return times[-1][1]
 
        l, r = 0, len(times)-1

        while l<r:

            m = l + (r-l+1)//2

        
            if times[m][0] < timestamp:
                
                l = m
            elif times[m][0] > timestamp:

                r = m-1
            else:
                return times[m][1]

        res = times[l][1] if times[l][0] <= timestamp else ""
        return res