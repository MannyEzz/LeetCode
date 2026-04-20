class Solution:
    def isPalindrome(self, x: int) -> bool:
        """
        x_str = str(x)
        half_len = int(len(x_str)/2)
        for i in range(half_len):
            if(x_str[i] != x_str[len(x_str)-i-1]):
                return False
        return True
        """
        if x < 0:
            return False
        x = str(x)
        left = 0
        right = len(x)-1

        while left < right:
            if x[left] != x[right]:
                return False
            right-=1,
            left+=1
        return True