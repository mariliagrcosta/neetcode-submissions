class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        columns = len(matrix[0])
        low = 0
        high = rows * columns - 1

        while low <= high:
            middle = (low + high) // 2
            row = middle // columns
            column = middle % columns

            if matrix[row][column] == target:
                return True
            elif matrix[row][column] < target:
                low = middle + 1
            else:
                high = middle - 1

        return False
