class Solution:
    def hammingWeight(self, n: int) -> int:
        bina = bin(n)
        return bina.count("1")