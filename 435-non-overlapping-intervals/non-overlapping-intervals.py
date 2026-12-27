class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        n=len(intervals)
        if n<=1:
            return 0
        res=[] # storing non overlapping intervals
        intervals.sort()
        res=[intervals[0]]
        for i in range(1,n):
            a=res[-1][0]
            b=res[-1][1]
            c=intervals[i][0]
            d=intervals[i][1]
            if b>c:
                if d<b:
                    res[-1]=[c,d]
            else:
                res.append([c,d])
        return n-len(res)