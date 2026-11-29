class Solution:
    def guessNumber(self, n: int) -> int:
        low, high = 1, n

        while low < high:
            middle = (low + high + 1) // 2  # round up
            guess_result = guess(middle)

            if guess_result >= 0:
                low = middle
            else:
                high = middle - 1

        return low
