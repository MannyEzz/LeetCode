class Solution:
    def romanToInt(self, s: str) -> int:
        LUP = {
            'I':1,
            'V':5,
            'X':10,
            'L':50,
            'C':100,
            'D':500,
            'M':1000,
        }
        total = 0
        for i in range(len(s)):
            currentValue = LUP[s[i]]
            if i < len(s)-1:
                nextValue = LUP[s[i+1]]
                if currentValue >= nextValue:
                    total+=currentValue
                else:
                    total-=currentValue
            else:
                total+=currentValue
        return total
        