class Solution:
    def mySqrt(self, x: int) -> int:
        high = 1

        while high * high <= x:
            high *= 2

        low = high // 2

        while low <= high:
            middle = (low + high) // 2
            square = middle * middle

            if square > x:
                high = middle - 1
            else:
                low = middle + 1

        return high
