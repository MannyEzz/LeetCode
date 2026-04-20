class Solution:
    def RLE(self, s:str) -> str:
        counter = 1
        RLE_str = []
        for i in range(len(s)):
            if i < len(s)-1 and s[i] == s[i+1]:
                counter+=1
            else:
                RLE_str.append(str(counter))
                RLE_str.append(s[i])
                counter = 1
        return "".join(RLE_str)
    
    def countAndSay(self, n: int) -> str:
        counterAndSay_output = "1"
        for i in range(n-1):
            counterAndSay_output = self.RLE(counterAndSay_output)
        
        return counterAndSay_output