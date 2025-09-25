
# mẫu chung của thuật toán quay lùi
'''
def Backtrack():     #### KHÔNG SỬ DỤNG ĐỆ QUY####
  S=A1
  k=1  
  while k>0:
    while S!=0:
      S[k]=S[k]-x[k]
      if (x1,x2,x3,.....,xk,...) là nghiệm:
        print(nghiệm)
        k+=1
    k-=1
'''
'''
def Backtrack(n):     ##### CÓ SỬ DỤNG ĐỆ QUY ###
  for (x thuộc Si):
    if (thấy nghiệm):
      print(nghiệm)
    else:
      Backtrack(n+1)
# ví dụ 1:    
''''''có 4 loại tiền 5k,10k,20k,50k. viết chương trình nhập vào số tiền cần đổi và in ra tất cả các cách đổi tiền từ 4 loại tiền trên'''
def doitien():
  N=int(input("So tien can doi: "))
  for a in range(0,N//5+1):
    for b in range (0,N//10+1):
      for c in range (0,N//20+1):
        for d in range (0,N//50+1):
          if a*5+b*10+c*20+d*50==N:    # với a=1, b,c,d=1.... với a=2, b,c,d=1 tiếp tục như vậy
            print(str(a)+' tờ 5k/'+str(b)+' tờ 10k/'+str(c)+' tờ 20k/'+str(d)+' tờ 50k')
#doitien()
# cách 2:       
def find_ways(amount, coins, current, index, result):
    if amount == 0:
        result.append(current.copy())
        return
    if amount < 0 or index >= len(coins):
        return
    
    # Include the coin at index
    current.append(coins[index])
    find_ways(amount - coins[index], coins, current, index, result)
    current.pop()

    # Exclude the coin at index and move to the next coin
    find_ways(amount, coins, current, index + 1, result)

def main():
    amount = int(input("Enter the amount: "))
    coins = [5, 10, 20, 50]
    result = []
    current = []

    find_ways(amount, coins, current, 0, result)

    for way in result:
        print(" ".join(map(str, way)))

if __name__ == "__main__":
    main()           
#ví dụ 2:           
"""

cho 1 bàn cờ vua 4*4, xếp 4 con hậu lên bàn cờ vua sao cho không con hậu nào ăn được con hậu khác

"""
# hàm in ra mảng a giao diện mảng hai chiều
def inra(a):
    n = len(a)
    for i in range(n):
        for j in range(n):
            if a[j] == i:  #  ~ nghĩa là nếu có con hậu ở vị trí đó thì in ra 1, còn không thì in ra 0
                print(1, end=' ')
            else:
                print(0, end=' ')
        print()
# hàm check xem có bị ăn không
def kiemtra(i, k):
    for j in range(k):
        if a[j] == i: # điều kiện để tránh cùng năm trên một hàng 
            return False
        elif abs(i - a[j]) == abs(k - j): # điều kiện để tránh nằm trên một đường chèo
            return False
    return True

def main(k):
    if k == n:
        inra(a)
        print('-----------------')
    else:
        for i in range(n):
            if kiemtra(i, k):
                a[k] = i
                main(k + 1)

n = 5
a = [0] * n
main(0)
            