from collections import deque

locFinder, locHider = map(int, input().split())
graph = deque([locFinder])
calculatedLoc = set()

timeCount = -1
while True:
    timeCount += 1
    for i in range(len(graph)):
        target = graph.popleft()
        if target in calculatedLoc:
            continue
        else:
            calculatedLoc.add(target)

        if target == locHider:
            print(timeCount)
            exit()
        else:
            graph.extend([target-1, target+1, target*2])