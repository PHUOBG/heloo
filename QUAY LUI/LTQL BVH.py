'''cho một vòng tròn n người, đánh số thứ tự từ 1->n, cho một số k kể từ người thứ nhất bắt đầu đếm,
mỗi khi đếm đến giá trị k thì xoá người đếm đến giá trị k.Viết code nhập vào n và k, thông báo ra màn
hình người cuối cùng còn lại.
ví dụ 1:
input:
n=5
k=2
output:
3
giải thích: 12345=1345=135=35=3'''


#cách dùng while
'''n=5
k=2
a=list(range(n+1))
a.pop(a[0]) #a=1,2,3,4,5
def main():
    i=0
    while len(a)>1:
        i=(i+k-1)%len(a)  
        a.pop(i)
    return a[0]
ketqua=main()
print(ketqua)
     
#cách dùng for, nhưng bị bug chưa fix    
n=3
k=2
a=list(range(n+1))
a.pop(a[0]) #a=1,2,3,4,5
def main():
    if len(a)==1:
        print(a)
    else:
        for i in range(0,len(a)):
            if (i+1)==k:
                a.pop(a[i])
                tam=a[0]
                a.pop(tam)
                a.append(tam)
                main() 
main()'''



        
''' cho một số nguyên dương n, tìm tất cả các cách phân tích thành tổng các số nguyên tố
, các cách phân tính là hoán vị thì không tính
ví dụ:
input:
n=6
#a=[2,3,5]
output:
[2,3]'''


#cách 1
# n=10
# i=2
# tamp=[]
# # n=i1*i2*...*in
# while n>1:
#     if n%i==0:
#        n=n//i
#        tamp.append(i)
#     else:
#         i+=1
# print(tamp)

        
# cách 2
'''
prime= [ True for i in range(1000001)]
prime[1]= False
p=2
while (p*p<=1000001):
    if (prime[p]==True):
        for i in range(p*p,1000001,p):
            prime[i]=False
    p+=1
    '''
'''s = []
tamp = []
n=10

def snt(n): #kiểm tra snt
    for i in range(2,(int(n**0.5)+1)): 
        if n%i==0:
            return False
    return True

for i in range(2,n+1): # tạo s=[2,3,5]
    if snt:
        s.append(i)       
    
def tohopchap(i, k): # tổ hợp chập i của xâu s có len(s) phần tử, ví dụ tổ hợp chập 2 của [2,3,5] :2,3; 2,5; 3,5
    if k == 0:
        return [tamp.copy()] 
    else:
        tong = []
        for j in range(i, len(s)):
            tamp.append(s[j])
            tong.extend(tohopchap(j + 1, k - 1))  
            tamp.pop()
        return tong

def tinhnhan(a): # tính tích của mảng, ví dụ [2,3] trả về 6 
    s=1
    for i in a:
        s*=i
    return s


for i in range(2, len(s) + 1):
    tong = tohopchap(0, i)
    for d in tong:
        if tinhnhan(d) == n:
            print(d)
'''
          

''' tìm tất cả các tổ hợp chập k của một tập hợp

ví dụ:
input: a=[1 , 2 , 3] ;   k = 2  
output: [1,2]  , [1,3]   ,   [2,3]    ''' 
 
 

'''def tohop(a,b,l,k,ketqua):
    if k==0:
        ketqua.append(b.copy())
    else:
        for i in range(l,len(a)):
            b.append(a[i])
            tohop(a,b,i+1,k-1,ketqua)
            b.pop() 
# main
a=[1,2,3]
k=2  # k phải bé hơn len(a)
b=[]
ketqua=[]
tohop(a,b,0,k,ketqua)
print(ketqua)

'''
'''
#include <iostream>
using namespace std;

void tohop(int a[], int b[], int l, int k, int n, int& index, int ketqua[][2]) {
    if (k == 0) {
        for (int i = 0; i < 2; i++) {
            ketqua[index][i] = b[i];
        }
        index++;
    } else {
        for (int i = l; i < n; i++) {
            b[2 - k] = a[i];
            tohop(a, b, i + 1, k - 1, n, index, ketqua);
        }
    }
}

int main() {
    const int n = 3;
    int a[n] = {1, 2, 3};
    const int k = 2;
    int b[k];
    int ketqua[3][k]; // Vì nCk với n=3, k=2 sẽ có 3 tổ hợp
    int index = 0;

    tohop(a, b, 0, k, n, index, ketqua);

    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < k; j++) {
            cout << ketqua[i][j] << " ";
        }
        cout << endl;
    }

    return 0;
}

'''


# sinh tất cả các dãy nhị phân độ dài n, ví dụ n=2: output: [0, 0]; [0, 1]; [1, 0]; [1, 1]
'''
def nhiphan(a,k):
    if k == n:
        print(a)
    else:
        for i in range(2):
            a[k] = i
            nhiphan(a,k+1) # đệ quy sai trở lại về for
n = 2
a = [0]*n  
nhiphan(a,0)'''



'''# nhập vào một số n, rồi sinh ra tất cả các hoán vị của số : 1...n
# ví dụ n= 12
# output:  1 2 ; 2 1
# tương tự nhị phân nhưng phải kiếm tra xem có thể gắn vào ko (nghĩa là đã có trùng chưa)

def kiemtra(i,k,a):
    for j in range(k):
        if a[j]==i:
            return False
    return True


def hoanvi(a,k):
    if k==n:
        print(a)
    else:
        for i in range(n):
            if kiemtra(i,k,a): # hàm kiểm tra xem có thể gắn được ko
                a[k]=i
                hoanvi(a,k+1)
n=2
a=[0] *n
hoanvi(a,0)'''











''' BÀI 1:
Thiết lập chương trình sinh tất cả các dãy nhị phân độ dài n cho trước.
ví dụ 1:
input: n=3
output:
[0, 0, 0]
[0, 0, 1]
[0, 1, 0]
[0, 1, 1]
[1, 0, 0]
[1, 0, 1]
[1, 1, 0]
[1, 1, 1]
ví dụ 2:
input: n=4
output:
[0, 0, 0, 0]
[0, 0, 0, 1]
[0, 0, 1, 0]
[0, 0, 1, 1]
[0, 1, 0, 0]
[0, 1, 0, 1]
[0, 1, 1, 0]
[0, 1, 1, 1]
[1, 0, 0, 0]
[1, 0, 0, 1]
[1, 0, 1, 0]
[1, 0, 1, 1]
[1, 1, 0, 0]
[1, 1, 0, 1]
[1, 1, 1, 0]
[1, 1, 1, 1]'''


n=4
a=[0]*n
listtamp=[]
def createpermutation(k):   #permutation: hoán vị
    if k==(n-1):
        listtamp.append(a.copy())
    else:
        for i in range(2):
            a[k]=i
            createpermutation(k+1)
createpermutation(0)
#listtamp=[[0, 0], [0, 1], [1, 0], [1, 1]]
for i in [0,1]:
   for j in listtamp:
       f=j.copy()
       f.insert(0,i) #tại ví trí thứ 0 chèn i vào đoá~
       print(f)



'''
BÀI 2:
Viết chương trinh sinh tất cả các xâu nhị phân độ dài n cho trước.
Ví dụ với n = 2 kết quả phải đưa ra 4 xâu sau: "00", "01", "10", "11".'''
'''n=2
a=[0]*n
def createbinary(k):
    if k==n:
        print(a.copy())
    else:
        for i in range(2):
            a[k]=i
            createbinary(k+1)
print(createbinary(0))'''



'''
BÀI 3:
Viết chương trình nhập số tự nhiên n và in ra tất cả các xâu ký tự là dãy ADN độ dài n.
Dãy ADN là dãy chứa các ký tự "A", "C", "G" và "T".
ví dụ 1:
input: n=2
output:
AA
AC
AG
AT
CA
CC
CG
CT
GA
GC
GG
GT
TA
TC
TG
TT'''
'''n=2
tamp=[0]*n
a=['A','C','G','T']
def createADN(k):
    if k==n:
        print(''.join(tamp))  # chuyển mảng thành xâu ahihi
    else:
        for i in a:
            tamp[k]=i
            createADN(k+1)
createADN(0)'''


'''
BÀI 4:
Cho trước số tự nhiên n, viết chương trình sinh và in ra tất cả các hoán vị của dãy [0, 1, ..., n-1].'''
            
'''
n=3
a=[0]*n


def check(a,i,k):
    for j in range(k):
        if a[j]==i:
            return False
    return True
def createpermutation(k):
    if k==n:
        print(a)
    else:
        for i in range(n):
            if check(a,i,k):
                a[k]=i
                createpermutation(k+1)
createpermutation(0)'''



'''
BÀI 5
Cho trước dãy A bao gồm n số nguyên khác nhau từng đôi một.
Viết chương trình sinh và in ra tất cả các hoán vị của dãy A
ví dụ
input: a=[4,2,7]
output:
[4, 2, 7]  
[4, 7, 2]
[2, 4, 7]
[2, 7, 4]
[7, 2, 4]
[7, 4, 2]
'''


'''a=[4,2,7]
n=len(a)
b=[0]*n

def check(a,b,i,k):
    for j in range(k):
        if b[j]==a[i]: # what tờ fuck man:))
            return False
    return True
def createpermutation(k):
    if k==n:
        print(b)
    else:
        for i in range(n):
            if check(a,b,i,k):
                b[k]=a[i] 
                createpermutation(k+1)
createpermutation(0)'''


'''
BÀI 6
Cho trước số tự nhiên n. Viết chương trình sinh và in ra tất cả các tập con của tập hợp S = {0, 1, ..., n-1}.
Ví dụ nếu n = 2 thì kết quả phải in ra dãy các tập hợp sau:
set(), {0}, {1}, {0, 1}

ví dụ 1:
input: n-2   s={0,1}
output:   {}, {0}, {1}, {0,1}

ví dụ 2:
input:  n=3  s={0,1,2}
output:  {}, {0}, {1}, {2}, {0,1}, {0,2}, {1,2}, {0,1,2}'''

# ý tưởng: tìm tổ hợp chập 

'''n=3
s=list(range(n)) # tạo xâu s={0,1,..,n-1}
tamp=[]
def tohopchap(i,k):# convolutional (combination: sự kết hợp): tổ hợp chập
    if k==0:
        print(tamp)
    else:
        for j in range(i, n):
            tamp.append(s[j])
            tohopchap(j+1,k-1)
            tamp.pop()
for i in range(n+1):
    if i==0:
        print([ 'rỗng'])
    else:
        tohopchap(0,i)'''

'''
BÀI 7
Bài toán tổng con (Subset Sum Problem).
 Cho trước dãy số bao gồm các số nguyên bất kỳ (có thể dương hoặc âm):  A = a1, a2, ..., an
và hằng số T cho trước.
Bài toán tổng con như sau: Cần tìm tất cả các dãy con:
1 ≤ i1 < i2 < ... < ik ≤ n 
sao cho:
ai1 + ai2 + ... + aik = T
Hãy thiết kế thuật toán vét cạn quay lui để giải quyết bài toán trên.
Ví dụ nếu A = [2, 4, 6, 8] và T = 8 thì sẽ có 2 nghiệm:
8 = 2 + 6
8 = 8

Ví dụ
input: A=[2,4,6,8]
output: [2,6] ; [8] '''


'''s = [2, 4, 6, 8]
n = len(s)
tamp = []
k = 8

def tohopchap(i, k):
    if k == 0:
        return [tamp.copy()] 
    else:
        tong = []
        for j in range(i, n):
            tamp.append(s[j])
            tong.extend(tohopchap(j + 1, k - 1))  
            tamp.pop()
        return tong

for e in s:
    if e==k:
        print(e)

for i in range(2, n + 1):
    tong = tohopchap(0, i)
    for d in tong:
        if sum(d) == k:
            print(d)'''


'''
BÀI 8
                      Bài toán tổng con. Dạng 2.
Cho trước dãy số bao gồm các số nguyên dương, khác nhau từng đôi một:
a1, a2, ..., an
và hằng số T cho trước.
Bài toán tổng con như sau: Cần tìm tất cả các dãy con:
1 ≤ i1 ≤ i2 ≤ ... ≤ ik ≤ n 
sao cho:
ai1 + ai2 + ... + aik = T
Hãy thiết kế thuật toán vét cạn quay lui để giải quyết bài toán trên.
Ví dụ :
input: A = [2,3,5] và T = 8
output:
[2,2,2,2]   =>  2 + 2 + 2 + 2 = 8
[2,3,3]     =>2 + 3 + 3 = 8
[3,5]       =>3 + 5 = 8'''

















    


#btvn

''' cho một số nguyên dương n, tìm tất cả các cách phân tích thành tổng các số nguyên dương
, các cách phân tính là hoán vị thì không tính
ví dụ
input:
n=6
output: 1+1+1+1+1+1;   1+1+1+1+2;  1+1+1+3;   1+1+4; 1+5; 2+2+2;  3+3 1+1+2+2;   1+2+3; 
  2+4  ;  6+0'''

