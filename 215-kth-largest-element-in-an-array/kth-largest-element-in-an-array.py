class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        maxheap=[]
        n=len(nums)
        for i in range(n):
            heapq.heappush(maxheap,-nums[i])
        # print(maxheap)
        for i in range(k-1):
            heapq.heappop(maxheap)
        return -maxheap[0]