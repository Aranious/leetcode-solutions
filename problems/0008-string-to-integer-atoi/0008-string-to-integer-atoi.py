class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)

        # 1. skip leading whitespace
        while i < n and s[i] == " ":
            i += 1

        # 2. sign
        sign = 1
        if i < n and s[i] in "+-":
            sign = -1 if s[i] == "-" else 1
            i += 1

        # 3. digits — accumulate, stop at first non-digit
        result = 0
        while i < n and s[i].isdigit():
            result = result * 10 + (ord(s[i]) - ord("0"))
            i += 1

        result *= sign

        # 4. clamp to 32-bit signed range
        INT_MIN, INT_MAX = -2**31, 2**31 - 1
        if result < INT_MIN:
            return INT_MIN
        if result > INT_MAX:
            return INT_MAX
        return result