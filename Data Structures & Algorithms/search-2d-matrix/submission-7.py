class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # left, right = 0, len(matrix) - 1

        # while left <= right :
        #     mid = (left + right) // 2

        #     if matrix[mid][0] <= target <= matrix[mid][-1] :
        #         # target is int this row --> perform binary search again on the row
        #         l2, r2 = 0, len(matrix[mid]) - 1
        #         while l2 <= r2 :
        #             mid2 = (l2 + r2) // 2
        #             if matrix[mid][mid2] == target :
        #                 return True
        #             elif matrix[mid][mid2] > target :
        #                 r2 = mid2 - 1
        #             else :
        #                 l2 = mid2 + 1
        #         break

            
        #     elif matrix[mid][0] > target :
        #         right = mid - 1
        #     else :
        #         left = mid + 1

        # return False

        # flatten
        rows, cols = len(matrix), len(matrix[0])
        left, right = 0, rows * cols - 1
        
        while left <= right :
            mid = (left + right) // 2

            if matrix[mid // cols][mid % cols] == target :
                return True
            elif matrix[mid // cols][mid % cols] > target :
                right = mid - 1
            else :
                left = mid + 1
        
        return False



