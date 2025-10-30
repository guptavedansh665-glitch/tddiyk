# Your code here
T = int(input())
for _ in range(T):
    N, X = map(int, input().split())
    if N % (X + 1) == 0:
        print("Gaurav wins")
    else:
        print("Anubhav wins")