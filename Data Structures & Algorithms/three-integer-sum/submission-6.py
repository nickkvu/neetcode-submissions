class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = set()
        nums.sort()

        left = 1
        right = len(nums) - 1

        # this handles duplicates
        for i, a in enumerate(nums) :
            if i > 0 and a == nums[i - 1]:
                continue

            target = -nums[i]
            left = i + 1
            right = len(nums) - 1

            while left < right :
                if nums[left] + nums[right] == target :
                    result.add((nums[i], nums[left], nums[right]))
                    left += 1
                    right -= 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
                elif nums[left] + nums[right] < target :
                    left += 1
                elif nums[left] + nums[right] > target :
                    right -= 1
        
        return list(result)