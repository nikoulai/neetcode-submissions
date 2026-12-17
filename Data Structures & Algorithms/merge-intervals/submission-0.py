class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        

        def merge(int1, int2):

            return [min(int1[0],int2[0]), max(int1[1],int2[1])]
            
        intervals.sort(key=lambda i: i[0])

        if len(intervals) <= 1:
            return intervals
        
        merged = []
        cur = intervals[0]


        for i in range(1,len(intervals)):

            test_int = intervals[i]

            if cur[1] >= test_int[0]:
                cur = merge(cur,test_int)
            else:

                merged.append(cur)
                cur = test_int
            
        
        merged.append(cur)


        return merged

