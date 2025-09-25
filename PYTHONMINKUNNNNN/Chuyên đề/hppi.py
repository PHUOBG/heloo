n, k = map(int, input().split())
a= [int(x) for x in input().split()]
f = [0]*(n+1)

tmp = 0; dct = {}

max_len = 0; pos = 0
for i in range(n):
    tmp += a[i]
    f[i] = tmp%k

    if(f[i] == 0):
        max_len = i+1
        pos = 0

    elif(f[i] not in dct):
        dct[f[i]] = i
    
    else:
        if(max_len < (i - dct[f[i]] - 1)):
            max_len = (i - dct[f[i]]) - 1 
            pos = dct[f[i]]

print(max_len, pos)



        

    


