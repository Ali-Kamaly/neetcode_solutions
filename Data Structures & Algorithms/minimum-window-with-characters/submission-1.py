class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_freq = {}
        for char in t:
            t_freq[char] = t_freq.get(char,0) + 1

        need = len(t_freq)
        have = 0

        l_pointer = 0
        window_freq = {}
        smallest_substring = s + "!"

        for r_pointer, char in enumerate(s):
            window_freq[char] = window_freq.get(char, 0) + 1
            if t_freq.get(char, 0)>0:
                if window_freq[char] == t_freq[char]:
                    have +=1
                    #met one of the requirements
            while have>=need:
                if r_pointer-l_pointer+1<len(smallest_substring):
                    smallest_substring = s[l_pointer:r_pointer+1]
                
                removed_char = s[l_pointer]
                window_freq[removed_char] -=1
                l_pointer+=1
                if t_freq.get(removed_char, 0)>0:
                    if window_freq[removed_char]<t_freq[removed_char]:
                        have-=1



        if len(smallest_substring)>len(s):
            return ""
        return smallest_substring