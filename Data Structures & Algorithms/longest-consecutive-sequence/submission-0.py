class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums = sorted(set(nums))  
        num = 0
        max_streak = 1

        while num < len(nums) - 1:
            streak = 1
            while num + streak < len(nums) and nums[num + streak] == nums[num + streak - 1] + 1:
                streak += 1
            max_streak = max(max_streak, streak)
            num += streak

        return max_streak
            