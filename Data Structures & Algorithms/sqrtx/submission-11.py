class Solution:
    def mySqrt(self, x: int) -> int:
        def binary_search(low: int, high: int) -> int:
            if low > high:
                return low

            middle = (low + high) // 2
            square = middle * middle

            if square < x:
                return binary_search(middle + 1, high)
            else:
                return binary_search(low, middle - 1)

        candidate = binary_search(0, x)

        return candidate if candidate * candidate == x else candidate - 1
