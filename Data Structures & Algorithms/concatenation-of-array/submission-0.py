class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums + nums

sol = Solution()
print(sol.getConcatenation([1,4,1,2]))