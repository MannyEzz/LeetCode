class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter
        # Use Counter to count occurrences of each element and resturn a dict
        return Counter(s) == Counter(t)
        """
        seen = {}

        if len(s) != len(t):
            return False
        
        for char in s:
            seen[char] = seen.get(char,0)+1

        for char in t:
            if char in seen:
                seen[char]-=1
                if seen[char] < 0:
                    return False
            else:
                return False
        return True
        """
        """
        s = "".join(sorted(s))
        t = "".join(sorted(t))
        if s == t:
            return True
        else:
            return False
        """