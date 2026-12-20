class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_size = 0 
        l_index = 0
        window_chars = {}

        for r_index, val in enumerate(s):
            if val not in window_chars:
                window_chars[val] = 0
            window_chars[val]+=1
            freq_char = max(window_chars, key = window_chars.get)
            if (r_index-l_index+1) - window_chars[freq_char] > k:
                removed_char = s[l_index]
                window_chars[removed_char] -= 1
                l_index +=1

            max_size = max(max_size, r_index-l_index+1)

        return max_size