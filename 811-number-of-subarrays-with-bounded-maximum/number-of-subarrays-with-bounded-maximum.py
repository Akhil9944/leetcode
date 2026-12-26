class Solution(object):
    def numSubarrayBoundedMax(self, nums, left, right):
        """
        :type nums: List[int]
        :type left: int
        :type right: int
        :rtype: int
        """
        def count_at_most(bound):
            total = 0
            streak = 0
            for x in nums:
                if x <= bound:
                    streak += 1
                    total += streak
                else:
                    streak = 0
            return total

        return count_at_most(right) - count_at_most(left - 1)