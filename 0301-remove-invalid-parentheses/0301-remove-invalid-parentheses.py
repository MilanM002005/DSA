class Solution:
    def isValid(self, s):
        cnt = 0

        for ch in s:
            if ch == '(':
                cnt += 1
            elif ch == ')':
                cnt -= 1

                if cnt < 0:
                    return False

        return cnt == 0

    def solve(self, i, s, curr, maxLen, ans):
        if len(curr) + (len(s) - i) < maxLen[0]:
            return

        if i == len(s):
            if self.isValid(curr):
                if len(curr) > maxLen[0]:
                    maxLen[0] = len(curr)
                    ans.clear()
                    ans.add(curr)
                elif len(curr) == maxLen[0]:
                    ans.add(curr)

            return

        if s[i] != '(' and s[i] != ')':
            curr += s[i]
            self.solve(i + 1, s, curr, maxLen, ans)
        else:
            curr += s[i]
            self.solve(i + 1, s, curr, maxLen, ans)

            curr = curr[:-1]
            self.solve(i + 1, s, curr, maxLen, ans)

    def removeInvalidParentheses(self, s):
        ans = set()
        maxLen = [0]
        self.solve(0, s, "", maxLen, ans)
        return list(ans)