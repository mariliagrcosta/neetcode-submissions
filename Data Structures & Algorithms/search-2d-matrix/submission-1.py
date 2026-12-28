class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix) - 1

        while top <= bottom:
            middle_row = (top + bottom) // 2

            if target < matrix[middle_row][0]:
                bottom = middle_row - 1
            elif target > matrix[middle_row][-1]:
                top = middle_row + 1
            else:
                break
        else:
            return False

        low = 0
        high = len(matrix[middle_row]) - 1

        while low <= high:
            middle_column = (low + high) // 2

            if matrix[middle_row][middle_column] == target:
                return True
            elif matrix[middle_row][middle_column] < target:
                low = middle_column + 1
            else:
                high = middle_column - 1

        return False
