str = input().strip()

if str == '':
    print(0)
else:
    print(str.strip().count(' ')+1)