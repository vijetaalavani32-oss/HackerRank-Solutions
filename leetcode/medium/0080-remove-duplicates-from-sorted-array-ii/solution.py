class Solution(object):
    def removeDuplicates(self, nums):
        if len(nums)==0:
            return 0
        k=2
        for i in range(1,len(nums)):
            if nums[i]!=nums[k-2]:
                nums[k]=nums[i]
                
                k +=1
        return k