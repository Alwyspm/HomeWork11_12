def count_vowels(s):
    vowels = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"

    if s == "":
        return 0

    count = 1 if s[0] in vowels else 0

    return count + count_vowels(s[1:])

print(count_vowels("Привет, мир!"))
