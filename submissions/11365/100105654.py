while True:
    text = input()
    if text == "END":
        exit()
    textList = list(text)
    textList.reverse()
    print("".join(textList))