class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i in range(len(nums)):
            if nums[i]==target:
                return i
        for j in range(len(nums)-1):
            if nums[j] < target and nums[j+1] > target :
                return j+1
        if target > nums[-1]:
            return len(nums)
        if target < nums[0]:
            return 0
