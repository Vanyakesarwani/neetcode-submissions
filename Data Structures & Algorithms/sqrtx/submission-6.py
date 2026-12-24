class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0 or x == 1:
            return x

        s,e = 1, x
        while s <= e:
            mid = s+(e-s)//2
            sq = (mid * mid)

            if sq == x:
                return mid
            elif sq > x:
                e = mid - 1
            else:
                s = mid + 1
        return int(e)