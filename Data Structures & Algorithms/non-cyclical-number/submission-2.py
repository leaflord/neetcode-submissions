
class Solution:
    def isHappy(self, n: int) -> bool:
        def sqsum(num):
            digs = []
            while num != 0:
                d = num % 10
                digs.append(d ** 2)
                num = num // 10
            return sum(digs)

        tort, hare = n, sqsum(n)
        while hare != tort:
            tort = sqsum(tort)
            hare = sqsum(sqsum(hare))
        return hare == 1