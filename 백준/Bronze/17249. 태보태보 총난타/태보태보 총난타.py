s = input()
count = 0

for i in range(len(s)):
    if s[i] == "@":
        count += 1
    elif s[i] == "(":
        i += 5
        print(count, end = " ")
        count = 0
print(count)