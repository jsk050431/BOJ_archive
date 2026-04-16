str = input()
for i in range(26):
    print(str.find(chr(97+i)), end=' ')
