def solution(arr, n, m):

    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    sum = 0

    for i in range(1, n):
        if i % m == 0:
            sum += arr[i]

    return sum
a=[int(x) for x in input().split()]
N = len(a)
M = int(input())
print(solution(a, N, M))