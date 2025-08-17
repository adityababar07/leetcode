def mergeAlternately(word1, word2):
    output = ""
    for i in range(min(len(word1), len(word2))):
        output+= word1[i]+word2[i]
    if len(word1) > len(word2):
        output += word1[min(len(word1), len(word2)):]
    else:
        output += word2[min(len(word1), len(word2)):]
    return output


# print(mergeAlternately("abc", "pqr"))
# print(mergeAlternately("ab", "pqrs"))
print(mergeAlternately("abcd", "pq"))