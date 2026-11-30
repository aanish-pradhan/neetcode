class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False # Not worth checking char frequency

        s_char_count = {}
        t_char_count = {}

        # Counting frequencies of chars in s and t
        for i in range(len(s)):
            s_char = s[i]
            t_char = t[i]

            s_char_count[s_char] = s_char_count.get(s_char, 0) + 1
            t_char_count[t_char] = t_char_count.get(t_char, 0) + 1

        for char, count in s_char_count.items():

            # Try and get count for that char in t_char_counts
            t_result = t_char_count.get(char, None) 

            if t_result is None: # char does not exist in t
                return False
            elif t_result != count: # char exists in t but not of same frequency
                return False

        return True # All chars in s, exist in t with the same frequency
            