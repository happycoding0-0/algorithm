# 문제 
# 알파벳 소문자, 대문자, 숫자 0-9중 하나가 주어졌을 때, 주어진 글자의 아스키 코드값을 출력하는 프로그램을 작성하시오.

#  0   0 0  0 0 0 0 0
# 128 64 32 16 8 4 2 1

# A : 0100 0001 , B: 01000010 , C: 01000011

# 8bit

# (소문자) 97 ~ 122 / 01000001 ~ 01011010: a,..., z
# (대문자) 65 ~ 90 / 01100001 ~ 01111010: A,.., Z
# (숫자) 48 ~ 57 /00110000 ~00111001: 0 ,1,...,9


# 비트 연산?
# down_alpha_bit = [0b01000001]
# up_alpha_bit = [0b01000001]


down_alpha = list("abcdefghijklmnopqrstuvwxyz")
up_alpha = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
#num = list(map(int, list('0123456789')))
num = list('0123456789')

# print(num.index(9))

down_alpha_dec = []
up_alpha_dec = []
num_dec = []



# down dec
for i in range(97,123):
    down_alpha_dec.append(i)
# print(down_alpha_dec)

# up dec
for i in range(65,91):
    up_alpha_dec.append(i)
# print(up_alpha_dec)

# num dec
for i in range(48,58):
    num_dec.append(i)
# print(num_dec)


T = str(input())

if T in down_alpha:
    # print("down_alpha:", down_alpha_dec[down_alpha.index(T)])
    print(down_alpha_dec[down_alpha.index(T)])
elif T in up_alpha:
    #  print("up_alpha:", up_alpha_dec[up_alpha.index(T)])
    print(up_alpha_dec[up_alpha.index(T)])
else:
    #  print("num_alpha:", num_dec[num.index(T)])
    print(num_dec[num.index(T)])








