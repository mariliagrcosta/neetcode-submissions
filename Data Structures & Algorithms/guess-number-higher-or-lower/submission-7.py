class Solution:
    def guessNumber(self, n: int) -> int:
        def binary_search(low: int, high: int) -> int:
            if low == high:
                return low

            middle = (low + high) // 2
            guess_result = guess(middle)

            if guess_result <= 0:
                return binary_search(low, middle)
            else:
                return binary_search(middle + 1, high)

        return binary_search(1, n)
