s = input()
i = 0

while i < len(s):
    if s[i:i+2] == "pi" or s[i:i+2] == "ka":
        i += 2
    elif s[i:i+3] == "chu":
        i += 3
    else:
        break

print("YES" if i == len(s) else "NO")