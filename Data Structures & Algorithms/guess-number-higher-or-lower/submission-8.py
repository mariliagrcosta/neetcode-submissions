class Solution:
    def guessNumber(self, n: int) -> int:
        def binary_search(low: int, high: int) -> int:
            if low == high:
                return low

            middle = (low + high + 1) // 2  # round up
            guess_result = guess(middle)

            if guess_result >= 0:
                return binary_search(middle, high)
            else:
                return binary_search(low, middle - 1)

        return binary_search(1, n)
