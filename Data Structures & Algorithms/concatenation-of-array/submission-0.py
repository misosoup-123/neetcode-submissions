class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [0] * len(nums) * 2
        for x, y in enumerate(nums):
            ans[x], ans[x+len(nums)] = y, y
        return ans