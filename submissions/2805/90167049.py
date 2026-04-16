treeNum, needHeight = map(int, input().split())
trees = list(map(int, input().split()))
height = [i for i in range(max(trees)+1)]
height_set = set()

start = 0
end = height[-1]
while True:
    h_target = (start+end)//2
    getHeight = sum(map(lambda x: x-h_target, list(filter(lambda x: x>h_target, trees))))
    
    if start == end:
        break
    
    elif getHeight < needHeight:
        end = h_target

    elif getHeight >= needHeight:
        start = h_target+1
        if getHeight == needHeight:
            height_set.add(h_target)

print(min(height_set))