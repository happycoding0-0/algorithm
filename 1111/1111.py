N = int(input())
S = list(map(int, input().split(" ")))
# if len(set(S)) == 1:
#     print(S[0])

if N == 1:
    print("A")
else:
    if len(set(S)) == 1:
        print(S[0])
    else:
        # S[i+1] = (S[i] * r) + d
        # S = [3 6 12 24 48]
        # S[1] = (S[0] * r) + d 
        # S[2] = (S[1] * r) + d
        # 6 = (3 * r) + d
        # 12 = (6 * r) + d
        if N > 2: # [3,6,12]
            # for i in range(N-1):
                #continue
                #S[i+1] - S[i+2]  = ((S[i] * r) + d) - ((S[i+1] * r) + d)
            if (S[0] - S[1]) == 0:
                print('B')
            else:
                r = int((S[1] - S[2]) / (S[0] - S[1]))
                d = (S[2]) - (S[1] *r)
                state=True
                if N > 3:
                    #  if S[3] == S[]
                    for i in range(N-1):
                          if S[i+1] == ((S[i] * r) + d):
                               #print(f"{S[i+1]} == (({S[i]} * {r}) + {d})")
                               #state=True
                               continue
                           
                          else:
                               #print(f"{S[i+1]} == (({S[i]} * {r}) + {d}) 다른데?")
                               state = False
                    if state:
                        print((S[N-1] *r) + d)
                    else: 
                        print('B')
                else: #N == 3
                    if S[1] == (S[0] *r) + d and S[2] == (S[1] *r) +d:
                        # print(r,d)
                        print((S[2]*r)+d)
                    else:
                         print('B')
                # if S[]
                # r1 = (S[2] - S[3]) // (S[1] - S[2])
                # d1 = S[3] - (S[2]*r1)
                # print(r,d)
                # print((S[N-1]*r) + d)
        else: # N == 2
                if (S[0] == S[1]):
                    print(S[0])
                else:
                    # S = [-1 ,2]
                    # 2 = (-1 * r) + d
                    # (r,d)  = (-1,1) , (-2,0) , (2,4)... > 1 이므로 'A'
                    print('A')  


