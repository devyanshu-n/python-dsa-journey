class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        empty = {}
        for i in range(len(nums)):
            need = target - nums[i]
            if need in empty:
                return[empty[need], i]
            empty[nums[i]] = i
        return[]


