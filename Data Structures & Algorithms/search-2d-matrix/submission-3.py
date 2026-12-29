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
                return target in matrix[middle_row]

        return False
