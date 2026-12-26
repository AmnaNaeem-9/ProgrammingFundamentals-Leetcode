class Solution:
    def toLowerCase(self, s: str) -> str:
        result = ""

        for i in range(len(s)):
            ch = s[i]
            if 'A' <= ch <= 'Z':
                result += chr(ord(ch) + 32)
            else:
                result += ch

        return result