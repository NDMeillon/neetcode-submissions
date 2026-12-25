class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in range(len(s)):
            if s[i] == "(" or s[i] == "{" or s[i] == "[":
                stack.append(s[i])
                continue
            elif s[i] == ")":
                if not stack:
                    return False
                if stack[-1] != "(":
                    return False
                stack.pop()
                continue
            elif s[i] == "}":
                if not stack:
                    return False
                if stack[-1] != "{":
                    return False
                stack.pop()
                continue
            elif s[i] == "]":
                if not stack:
                    return False
                if stack[-1] != "[":
                    return False
                stack.pop()
                continue
        if not stack:
            return True
        else:
            return False