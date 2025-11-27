def generate_string_permutations(s, index, result):
    s = list(s)  

    def backtrack(i):
        if i == len(s):
            result.append("".join(s))
            return

        for j in range(i, len(s)):
            s[i], s[j] = s[j], s[i]

            backtrack(i + 1)

            s[i], s[j] = s[j], s[i]

    backtrack(index)


result = []
generate_string_permutations("abc", 0, result)
print(result)
