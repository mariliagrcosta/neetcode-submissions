class Solution:
    def mySqrt(self, x: int) -> int:
        def binary_search(low: int, high: int) -> int:
            if low > high:
                return high

            middle = (low + high) // 2
            square = middle * middle

            if square < x:
                return binary_search(middle + 1, high)
            elif square > x:
                return binary_search(low, middle - 1)
            else:
                return middle

        return binary_search(0, x)
