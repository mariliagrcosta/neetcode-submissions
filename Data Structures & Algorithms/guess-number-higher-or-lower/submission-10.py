class Solution:
    def guessNumber(self, n: int) -> int:
        low, high = 1, n

        while low <= high:
            segment_size = (high - low) // 3
            first_middle = low + segment_size
            second_middle = high - segment_size

            first_result = guess(first_middle)

            if first_result == 0:
                return first_middle
            elif first_result == -1:
                high = first_middle - 1
            else:
                second_result = guess(second_middle)

                if second_result == 0:
                    return second_middle
                elif second_result == 1:
                    low = second_middle + 1
                else:
                    low = first_middle + 1
                    high = second_middle - 1
