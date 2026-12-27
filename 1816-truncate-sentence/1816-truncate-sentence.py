class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        result = ""
        spaces = 0

        for i in range(len(s)):
            if s[i] == " ":
                spaces += 1
                if spaces == k:
                    break
            result += s[i]

        return result