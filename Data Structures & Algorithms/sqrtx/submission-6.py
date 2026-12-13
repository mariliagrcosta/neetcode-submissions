class Solution:
    def mySqrt(self, x: int) -> int:
        low, high = 0, x

        while low <= high:
            middle = (low + high) // 2
            square = middle * middle

            if square < x:
                low = middle + 1
            else:
                high = middle - 1

        return low if low * low == x else low - 1
