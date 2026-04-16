str = input()
for i in range(26):
    if chr(97+i) in str:
        print(str.find(chr(97+i)), end=' ')
    else:
        print(-1, end=' ')