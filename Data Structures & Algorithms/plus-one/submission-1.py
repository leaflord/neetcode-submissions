class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        pos = len(digits) - 1
        digits[pos] += 1
        while pos > 0:
            if digits[pos] == 10:
                digits[pos - 1] += 1
                digits[pos] = 0
            pos -= 1
        
        if digits[0] == 10:
            digits[pos] = 0
            digits.insert(0, 1)
        return digits