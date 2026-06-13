def first_non_repeating_char(s):
    freq = {}

    # Count frequencies
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    # Find first character with frequency 1
    for i in range(len(s)):
        if freq[s[i]] == 1:
            return i

    return -1


# Input
s = input("Enter string: ")

print("Output:", first_non_repeating_char(s))