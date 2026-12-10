class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nums_dict = {}

        for i, n in enumerate(nums):
            nums_dict[n] = i

        for op in operations:
            old = op[0]
            new = op[1]
            i = nums_dict.get(old)
            nums[i] = new
            nums_dict[new] = nums_dict.pop(old) 

        return nums
