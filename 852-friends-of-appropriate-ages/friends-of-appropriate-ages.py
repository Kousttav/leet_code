class Solution:
    def numFriendRequests(self, ages: list[int]) -> int:
        ages.sort()
        c = 0
        n = len(ages)

        import bisect

        for age in ages:
            left = bisect.bisect_right(ages, 0.5 * age + 7)
            right = bisect.bisect_right(ages, age)

            c += max(0, right - left - 1)

        return c