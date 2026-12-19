class Solution:
    def mySqrt(self, x: int) -> int:
        def binary_search(low: int, high: int) -> int:  # high is exclusive
            if low >= high:
                return low - 1

            middle = (low + high) // 2
            square = middle * middle

            if square < x:
                return binary_search(middle + 1, high)
            elif square > x:
                return binary_search(low, middle)
            else:
                return middle

        return binary_search(0, x + 1)
