m,d = map(int, input().split())
m_days = [31,28,31,30,31,30,31,31,30,31,30,31]
sum_days = sum(m_days[:m-1])+d
result = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]
print(result[sum_days%7])