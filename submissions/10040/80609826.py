def most_voted_game(N, M, A, B):
    # 각 경기의 표수를 저장하는 리스트
    votes = [0] * N
    
    for bj in B:
        for i in range(N):
            if A[i] <= bj:
                votes[i] += 1
                break

    # 가장 많은 표를 얻은 경기의 인덱스를 찾기
    max_votes = max(votes)
    most_voted_game_index = votes.index(max_votes) + 1  # 1-based index

    return most_voted_game_index

# 입력 예제
N,M = map(int, input().split())
A = []
B = []
for i in range(N):
    a.append(int(input()))
for j in range(M):
    b.append(int(input()))

# 함수 호출 및 출력
print(most_voted_game(N, M, A, B))
