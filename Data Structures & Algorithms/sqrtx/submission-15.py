class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x

        smaller_root = self.mySqrt(x >> 2) << 1
        larger_root = smaller_root + 1

        if larger_root * larger_root > x:
            return smaller_root

        return larger_root
