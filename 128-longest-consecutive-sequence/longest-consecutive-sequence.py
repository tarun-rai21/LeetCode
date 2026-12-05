class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums = set(nums)
        if not nums:
            return 0
        max_seq = 1
        for num in nums:
            curr_seq = 1
            if (num-1) not in nums:
                while (num+1) in nums:
                    curr_seq += 1
                    num += 1
                max_seq = max(max_seq, curr_seq)
        return max_seq