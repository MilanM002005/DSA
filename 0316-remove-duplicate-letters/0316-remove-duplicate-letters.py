class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        if len(s) < 1:
            return s

        sb = []
        a1 = [0] * 26
        a2 = [False] * 26

        for i in range(len(s)):
            a1[ord(s[i]) - ord('a')] = i

        for i in range(len(s)):
            currChar = s[i]
            currIdx = ord(currChar) - ord('a')
            if a2[currIdx]:
                continue

            while (
                len(sb) > 0
                and sb[-1] > currChar
                and a1[ord(sb[-1]) - ord('a')] > i
            ):
                a2[ord(sb[-1]) - ord('a')] = False
                sb.pop()

            sb.append(currChar)
            a2[currIdx] = True

        return ''.join(sb)