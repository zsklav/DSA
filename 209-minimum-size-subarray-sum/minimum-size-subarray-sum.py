class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        mini=float('inf')
        n=len(nums)
        l=0
        r=0
        currsum=0
        while r<n:
            currsum+=nums[r]
            # if currsum<target:
            #     r+=1
            while currsum>=target:
                #  try to reduce the window
                mini=min(mini,r-l+1) # update mini first
                currsum-=nums[l]
                # move the left pointer
                l+=1
            r+=1
        if mini==float("inf"):
            return 0
        else:
            return mini

        