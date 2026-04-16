for i in range(3):

    a = input()

    if not('z' in a):
        
        for j in range(2-i):
            input()

        print(int(a)+3-i)
        break