class Solution:
    def mySqrt(self, x: int) -> int:
        root = 0
        bit = 1 << 15  # answer fits in 16 bits

        while bit:
            candidate = root | bit

            if candidate * candidate <= x:
                root = candidate

            bit >>= 1

        return root
