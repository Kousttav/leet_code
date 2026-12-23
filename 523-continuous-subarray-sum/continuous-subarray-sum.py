class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        l = r = 0
        s = 0
        d = {0: -1}

        while r < len(nums):
            s += nums[r]

            rem = s % k

            if rem in d:
                if r - d[rem] >= 2:
                    return True
            else:
                d[rem] = r

            r += 1

        return False