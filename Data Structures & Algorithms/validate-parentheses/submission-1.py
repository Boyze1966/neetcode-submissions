class Solution:
    def isValid(self, s: str) -> bool:
        pairs_dict = { ")": "(", "]": "[", "}": "{"}
        stack=[] #list
        for c in s:
            if c in pairs_dict:
                if not stack or stack[-1] != pairs_dict[c]:
                    return False
                stack.pop()
            else:
                stack.append(c)
        return not stack