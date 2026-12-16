s = input()
possible = False
canSay = []

for i in range(len(s)):
    if i+1 < len(s) and s[i] == "p" and s[i+1] == "i":
        canSay.append(s[i])
        canSay.append(s[i+1])
        i += 1
    elif i+1 < len(s) and s[i] == "k" and s[i+1] == "a":
        canSay.append(s[i])
        canSay.append(s[i+1])
        i += 1
    elif i+2 < len(s) and s[i] == "c" and s[i+1] == "h" and s[i+2] == "u":
        canSay.append(s[i])
        canSay.append(s[i+1])
        canSay.append(s[i+2])
        i += 2

if len(s) == len(canSay):
    print("YES")
else:
    print("NO")