"""
Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".
"""
def longestCommonPrefix(strs):
        strs.sort()
        s = ""
        i = 0
        length = len(strs)

        while i < len(strs[0]):
            if strs[0][i] == strs[length - 1][i]:
                s += strs[0][i]
            else:
                break
            i += 1

        return s
strs=["flight","flow","flames"]
print("the longest common prefix string is= ",longestCommonPrefix(strs))
            