

def split_escaped(s: str) -> list[str]:
    if not s:
        return [""]

    result = []
    current = []
    ptr = 0

    while ptr < len(s):
        if s[ptr] == "\\" and ptr + 1 < len(s):
            current.append(s[ptr + 1])
            ptr += 2
        elif s[ptr] == "|":
            result.append("".join(current))
            current = []
            ptr += 1
        else:
            current.append(s[ptr])
            ptr += 1

    result.append("".join(current))
    return result


"""
The algorithm works as a single iteration through the original string. When the ptr lands on any character, we
care about whether it is a backslash, '|', or if its any other character. If the ptr lands on a '\\' then we need to 
escape the following character regardless of what it is. All that means is we add the following character into our result without
the leading backslash. If the ptr lands on a backslash but the backslash is the end of the string then we add the backslash
into our result. Once the ptr sees a '|' we tie off the current field and start another. Originally, I had thought that 
the split method would be useful but instead I went with two auxiliary lists. Finally, if the ptr lands on anything other than
a backslash or '|' then we can just add the current character to the field as is. Once we break out of the loop we must remember
that we may have not tied off the final field so we append our last field to the result. This time complexity is O(n) where n is the size of s
and the space complexity is slightly tricky but current and result store up to n characters so also O(n).
"""

print(split_escaped("a|b|c"))
# ["a", "b", "c"]

print(split_escaped(r"a\|b|c"))
# ["a|b", "c"]

print(split_escaped(r"a\\|b"))
# ["a\\", "b"]

print(split_escaped("a||b|"))
# ["a", "", "b", ""]

print(split_escaped(r"a\q|b"))
# ["aq", "b"]

print(split_escaped("abc\\"))
# ["abc\\"]

print(split_escaped(""))
