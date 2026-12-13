class Solution:
    def replaceDigits(self, s: str) -> str:
        # using string extension method:
        # new = ''
        # for i in range(len(s)):
        #     if i % 2 != 0:
        #         prev_char = s[i-1]
        #         shift = int(s[i])
        #         new_char = chr(ord(prev_char) + shift)
        #         new += new_char
        #     else:
        #         new += s[i]

        # using list conversion method:
        new = list(s)

        # for i in range(0, len(new) - 1, 2):
        #     new[i+1] = chr(ord(new[i]) + int(new[i+1]))

        # can also use i as the digit position instead of the letter position
        for i in range(1, len(new), 2):
            new[i] = chr(ord(new[i-1]) + int(new[i]))
        return "".join(new)
        
