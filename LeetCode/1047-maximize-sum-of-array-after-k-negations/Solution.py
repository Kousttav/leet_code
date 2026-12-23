class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        while(k>0):
            min_v=float('inf')
            min_i=0
            for i,v in enumerate(nums):
                if min_v>v:
                    min_v=v
                    min_i=i
            print(min_v)
            nums[min_i]*=-1
            k-=1
        return sum(nums)    

        