class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Simple check 
        if len(s) != len(t):
            return False 
        # All we care about is the letters and their frquency, hash map comparison suffices
        map_s = {}
        map_t = {}
        for i in s:
            if i in map_s:
                map_s[i] += 1
            else:
                map_s[i] = 1
        for j in t:
            if j in map_t:
                map_t[j] += 1 
            else:
                map_t[j] = 1
        if map_s == map_t:
            return True 
        else:
            return False 