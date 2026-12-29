def next_sum(n):
    total = 0
    while n > 0:
        n, digit = divmod(n, 10)
        total = total + digit*digit
    return total

class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            n = next_sum(n)
        return True

        