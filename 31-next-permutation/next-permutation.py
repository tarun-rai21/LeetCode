class Solution:
    def reverse(self, start: int, end: int, nums: list[int]) -> None:
        while (start<end):
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1

    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i = len(nums)-2
        while i >= 0 and nums[i]>= nums[i+1]:
            i -= 1

        if (i>=0):
            j = len(nums)-1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        
        self.reverse(i+1, len(nums)-1, nums)