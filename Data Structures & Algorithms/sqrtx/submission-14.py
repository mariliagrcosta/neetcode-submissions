class Solution:
    def mySqrt(self, x: int) -> int:
        def ternary_search(low: int, high: int) -> int:
            if low > high:
                return high

            segment_size = (high - low) // 3
            first_middle = low + segment_size
            second_middle = high - segment_size

            first_square = first_middle * first_middle
            second_square = second_middle * second_middle

            if first_square > x:
                return ternary_search(low, first_middle - 1)
            elif second_square <= x:
                return ternary_search(second_middle + 1, high)
            else:
                return ternary_search(first_middle + 1, second_middle - 1)

        return ternary_search(0, x)
