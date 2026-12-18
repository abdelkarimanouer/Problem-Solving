class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        add = 0
        mul = 1
    
        while n > 0:
            d = n % 10
            add += d
            mul *= d
            n = n // 10

        return mul - add
