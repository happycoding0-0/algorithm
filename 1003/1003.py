# # output: z o


# # 첫번째 줄
# T = int(input()) # 테스트 케이스 
# N = [] # 0,1의 개수 구할 정수 저장


# z = 0 # the number of zeros
# o = 0 # the number of ones

# # tuple (z,o) or 2 차원 배열 [ [z,o] ,....]
# CNT = []

# # 두번째 줄부터 입력받기
# for i in range(T):
#     N.append(int(input()))



# for i in range(len(N)):
#     print()



# # 결과: 0의 개수 1의 개수
# for i in range(len(CNT)):
#     print(CNT[i][0],CNT[i][1])



# -----다시 생각

# 규칙을 일반화: f1(1,0) f2(1,1) f3(2,1) f4(3,2) f5(5,3) ... fn(fn-1[0] + fn-2[0] , fn-1[1] + fn-2[1])


# import time

# F = [(1,0) , (1,1)]
# n = 2
# while True:

#     F.append((F[n-1][0] + F[n-2][0], F[n-1][1] + F[n-2][1]))
    
#     print(F)
#     n += 1
#     # time.sleep(1)



# # 입력받은 N 중 최대까지 구하면됨.

# T = int(input())
# N = []
# for i in range(T):
#     N.append(int(input()))

# N_max = max(N)


# # 처음 실행시 F1,F2 존재
# # 튜플 형태

# F = [(1,0), (1,1)]

# cnt = 2
# # N_max 까지만 구하기
# while cnt <= N_max:
#     F.append((F[cnt-2][0]+F[cnt-1][0],F[cnt-2][1]+F[cnt-1][1]))
#     cnt+=1
# # print(F)
# # print(len(F))

# for i in N:
#     print(F[i-1][0],F[i-1][1])
    





    


# 입력받은 N 중 최대까지 구하면됨.

T = int(input())
N = []
for i in range(T):
    N.append(int(input()))

N_max = max(N)


# 처음 실행시 F1,F2 존재
# 튜플 형태

# 0,1,2,3,...,n
# (0개수,1개수) 
F = [(1,0), (0,1)]

cnt = 0
# N_max 까지만 구하기
while cnt <= N_max:
    F.append((F[cnt][0]+F[cnt+1][0],F[cnt][1]+F[cnt+1][1]))
    cnt+=1
# print(F)
# print(len(F))

for i in N:
    print(F[i][0],F[i][1])
    



