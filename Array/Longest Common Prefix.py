def longestCommonPrefix(strs):
    prefix = ""
    for k in range(len(min(strs, key=len))):
        for i in range(len(strs)):
            if i+1 < len(strs):
                if strs[i+1][k] == strs[i][k]:
                    continue
                else:
                    return prefix
        prefix += strs[i][k]
    return prefix
                

print(longestCommonPrefix(["flower","flower","flower","flower"])) 