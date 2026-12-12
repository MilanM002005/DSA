from collections import deque

class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        def valid(text):
            balance = 0
            for ch in text:
                if ch == '(':
                    balance += 1
                elif ch == ')':
                    balance -= 1
                    if balance < 0:
                        return False
            return balance == 0

        queue = deque([s])
        seen = {s}
        while queue:
            level = list(queue)
            answers = [text for text in level if valid(text)]
            if answers:
                return answers
            for text in level:
                queue.popleft()
                for i, ch in enumerate(text):
                    if ch not in '()' or (i and text[i - 1] == ch):
                        continue
                    candidate = text[:i] + text[i + 1:]
                    if candidate not in seen:
                        seen.add(candidate)
                        queue.append(candidate)
        return ['']