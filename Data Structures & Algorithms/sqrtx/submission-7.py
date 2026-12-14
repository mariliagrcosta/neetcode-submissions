class Solution:
    def mySqrt(self, x: int) -> int:
        low, high = 0, x + 1  # high is exclusive

        while low < high:
            middle = (low + high) // 2
            square = middle * middle

            if square < x:
                low = middle + 1
            elif square > x:
                high = middle
            else:
                return middle

        return low - 1
