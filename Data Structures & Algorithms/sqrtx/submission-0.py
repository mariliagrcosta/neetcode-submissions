class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x

        estimate = 1 << ((x.bit_length() + 1) // 2)

        while estimate * estimate > x:
            estimate = (estimate + x // estimate) // 2

        return estimate
