class Solution:
    def isValid(self, s: str) -> bool:
        def is_mirror(c1, c2):
            if c1 == '(' and c2 == ')':# or c2 == '(' and c1 == ')':
                return True
            elif c1 == '[' and c2 == ']':# or c2 == '[' and c1 == ']':
                return True
            elif c1 == '{' and c2 == '}':# or c2 == '{' and c1 == '}':
                return True

        if len(s) % 2 == 1:
            return False

        else:

            while '()' in s or '[]' in s or '{}' in s:
                s = s.replace('()', '')
                s = s.replace('{}', '')
                s = s.replace('[]', '')

            for i in range(len(s)//2):
                if not is_mirror(s[i], s[len(s)-i-1]):
                    return False
        
        return True
        