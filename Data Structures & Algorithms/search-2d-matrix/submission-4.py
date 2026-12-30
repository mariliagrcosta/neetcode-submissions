class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        columns = len(matrix[0])

        def binary_search(low, high):
            if low > high:
                return False

            middle = (low + high) // 2
            row = middle // columns
            column = middle % columns

            if matrix[row][column] == target:
                return True
            elif matrix[row][column] < target:
                return binary_search(middle + 1, high)
            else:
                return binary_search(low, middle - 1)

        return binary_search(0, rows * columns - 1)
