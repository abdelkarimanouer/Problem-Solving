class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        n_str = str(n)
        n_ls = list(n_str)
        mul = 1
        add = 0
        for n in n_ls:
            mul *= int(n)
            add += int(n)

        return mul - add
