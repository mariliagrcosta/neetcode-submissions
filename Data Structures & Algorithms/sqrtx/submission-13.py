class Solution:
    def mySqrt(self, x: int) -> int:
        low, high = 0, x

        while low <= high:
            segment_size = (high - low) // 3
            first_middle = low + segment_size
            second_middle = high - segment_size
            first_square = first_middle * first_middle
            second_square = second_middle * second_middle

            if first_square > x:
                high = first_middle - 1
            elif second_square <= x:
                low = second_middle + 1
            else:
                low = first_middle + 1
                high = second_middle - 1

        return high
