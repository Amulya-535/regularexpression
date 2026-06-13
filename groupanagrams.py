def group_anagrams(words):

    groups = {}

    for word in words:

        key = "".join(sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())


# Input
words = input("Enter words separated by space: ").split()

result = group_anagrams(words)

print("Output:")
for group in result:
    print(group)