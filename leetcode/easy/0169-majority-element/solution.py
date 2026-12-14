class Solution(object):
    def majorityElement(self, nums):
        if len(nums) == 0:
            return 0

        candidate = None
        count = 0

        for i in nums:
            if count == 0:
                candidate = i

            if i == candidate:
                count += 1
            else:
                count -= 1

        return candidate