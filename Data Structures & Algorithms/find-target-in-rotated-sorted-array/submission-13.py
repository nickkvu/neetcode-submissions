class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r :
            # Sorted List
            if nums[l] <= nums[r] :
                break

            mid = (l + r) // 2

            if nums[mid] == target :
                return mid

            # Left Siding
            elif nums[l] <= nums[mid] :
                if target < nums[l] or target > nums[mid] :
                    l = mid + 1
                else :
                    r = mid - 1
            
            # Right Siding
            else :
                if target > nums[r] or target < nums[mid] :
                    r = mid - 1
                else :
                    l = mid + 1

        # Normal BS For Sorted Array
        while l <= r :
            mid = (l + r) // 2

            if nums[mid] == target :
                return mid
            
            elif target > nums[mid] :
                l = mid + 1
            
            else :
                r = mid - 1 

        return -1