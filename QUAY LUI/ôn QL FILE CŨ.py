########################################### FILE QUAY LUI QUANGLE ##################################################################################################################

# form chung của thuật toán quay lùi


'''
def backtrack(): // KHÔNG SỬ DỤNG ĐỀ QUY
    s=a1
    k=1
    while (k>0):
        s[k] -= x[k]
        if (x1,x2,x3,... ) là nghiệm:
            print(nghiệm)
            k+=1
    k-=1
'''
'''
def backtrack(n): // SỬ DỤNG ĐỆ QUY
    for (x thuộc si):
        if (thấy nghiệm):
            print(nghiệm)
        else:
            backtrack(n+1)
'''

# có 4 loại tiền 5k,10k,20k,50k. viết chương trình nhập vào số tiền
# cần đổi và in ra tất cả các cách đổi tiền từ 4 loại tiền trên


# cách 1: giải trâu
'''
def doitien():
    n= int(input())
    for a in range( 0, n//5+1):
        for b in range(0, n//10+1):
            for c in range(0, n//20+1):
                for d in range(0, n//50+1):
                    if a*5+b*10+ c*20+ d*50==n:
                         print(str(a)+' tờ 5k/'+str(b)+' tờ 10k/'+str(c)+' tờ 20k/'+str(d)+' tờ 50k')
doitien()
'''
# cách 2: quay luii
'''
def backtrack(s, start):
    if s == 0:
        res.append(temp.copy())
        return
    if s < 0 or start >= len(tien):
        return
    
    temp.append(tien[start])
    backtrack(s - tien[start], start)
    temp.pop()
    
    backtrack(s, start + 1)

res = []
tien = [5, 10, 20, 50]
temp = []
n = int(input())
backtrack(n, 0)

for i in res:
    print(i)
'''


# cho 1 bàn cờ vua 4*4, xếp 4 con hậu lên bàn cờ 
# vua sao cho không con hậu nào ăn được con hậu khác


'''
#include <bits/stdc++.h>
using namespace std;

const int n = 5;
int a[n] = {0};


void inra(int a[]) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (a[j] == i) { // neu hau o vi tri do
                cout << 1 << " ";
            } else {
                cout << 0 << " ";
            }
        }
        cout << "\n";
    }
    cout << "------------------------------\n";
}

// check xem co bi hau an ko
bool check(int i, int k) {
    for (int j = 0; j < k; j++) {
        if (a[j] == i) {  // hau nam o hang i, tranh hang i
            return false;
        } else if (abs(i - a[j]) == abs(k - j)) {  // dk tranh duong cheo, trong do k la cot, tranh tu 0-> k
            return false;
        }
    }
    return true;
}

void res(int k) {
    if (k == n) {
        inra(a);
    } else {
        for (int i = 0; i < n; i++) {
            if (check(i, k)) {
                a[k] = i;
                res(k + 1);
            }
        }
    }
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
	
    res(0);
    
    return 0;
}
'''

''' 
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
'''

#################################### FILE LUYỆN TẬP BÙI VIỆT HÀ #####################################################################



# cho một vòng tròn n người, đánh số thứ tự từ 1->n, cho một số k kể từ người thứ nhất bắt đầu đếm,
# mỗi khi đếm đến giá trị k thì xoá người đếm đến giá trị k.Viết code nhập vào n và k, thông báo ra màn
# hình người cuối cùng còn lại.
# ví dụ 1:
# input:
# n=5
# k=2
# output:
# 3
# giải thích: 12345=1345=135=35=3

# cách này đéo phải quay lui, có tính quy luật
'''
n=5
k=2
a= list( range(1,n+1))
def main():
    i=0
    while (len(a)>1):
        i=(i+k-1)% len(a) # (0+2-1)=1%5 -> bỏ hết số 1.... tương tự bỏ hết số 2
#12345=1345=135=35=3 ví dụ bỏ 2,4 còn lại 35-> bỏ 5
        a.pop(i)
    return a[0]
print(main())
'''
# Cách trâu do fuong ngu ngơ thích trâu bò đã code# chú ý cực kỳ trâu:__))
# nhưng nó chính xác là quay lui
'''#cách dùng for, nhưng bị bug chưa fix    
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

#  cho một số nguyên dương n, tìm tất cả các cách phân tích thành tổng các số nguyên tố
# , các cách phân tính là hoán vị thì không tính
# ví dụ:
# input:
# n=6
# #a=[2,3,5]
# output:
# [2,3]

# cách 1: dùng quay lui tổ hợp chập
''' 
s=[]
temp=[]
n=10

prime =[ True for i in range(1000001) ]

prime[1]= False
while (p*p<=1000001):
    if (prime[p]== True):
        for i in range(p*p, 1000001, p):
            prime[i]= False
        p+=1
for i in range(2,n+1):
    if prime(i):
        s.append(i)
        
def to_hop_chap(i,k):# tổ hợp chập i của xâu s có len(s) phần tử, ví dụ tổ hợp chập 2 của [2,3,5] :2,3; 2,5; 3,5
    if k == 0:
        return [ temp.copy()]
    else:
        tong=[]    
        for j in range( i, len(s)):
            temp.append(s[j])
            tong.extend(tohopchap(j + 1, k - 1))
            temp.pop()
        return tong
def tinh_nhan(x):
    res=1
    for i in x:
        res*=i
    return res
for i in range(2, len(s)+1):
    tong= to_hop_chap(0,i)
    for l in tong:
        if tinh_nhan(l)==n:
            print (l)
'''

# tìm tất cả các tổ hợp chập k của một tập hợp

# ví dụ:
# input: a=[1 , 2 , 3] ;   k = 2  
# output: [1,2]  , [1,3]   ,   [2,3] 


# py
'''
def tohop(a,b,l,k,ketqua):
    if k==0:
        ketqua.append(b.copy())
    else:
        for i in range(l,len(a)):
            b.append(a[i])
            tohop(a,b,i+1,k-1, ketqua)
            b.pop()
a=[1,2,3]
k=2
b=[]
ketqua=[]
tohop(a,b,0,k,ketqua)
print(ketqua)
'''
# c++
'''
#include <bits/stdc++.h>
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
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    const int n = 3;
    int a[n] = {1, 2, 3};
    const int k = 2;
    int b[k];
    int ketqua[3][k];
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
def nhi_phan(a,k):
    if (k==n):
        print(a)
    else:
        for i in range(2):
            a[k]=i
            nhi_phan(a,k+1)
n=2
a=[0]*n
nhi_phan(a,0)
'''

# HOÁN VỊ:
# nhập vào một số n, rồi sinh ra tất cả các hoán vị của số : 1...n
# ví dụ n= 12
# output:  1 2 ; 2 1
# tương tự nhị phân nhưng phải kiếm tra xem có thể gắn vào ko (nghĩa là đã có trùng chưa)
''' 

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
hoanvi(a,0)
'''




# Thiết lập chương trình sinh tất cả các dãy nhị phân độ dài n cho trước.
# ví dụ 1:
# input: n=3
# output:
# [0, 0, 0]
# [0, 0, 1]
# [0, 1, 0]
# [0, 1, 1]
# [1, 0, 0]
# [1, 0, 1]
# [1, 1, 0]
# [1, 1, 1]
# ví dụ 2:
# input: n=4
# output:
# [0, 0, 0, 0]
# [0, 0, 0, 1]
# [0, 0, 1, 0]
# [0, 0, 1, 1]
# [0, 1, 0, 0]
# [0, 1, 0, 1]
# [0, 1, 1, 0]
# [0, 1, 1, 1]
# [1, 0, 0, 0]
# [1, 0, 0, 1]
# [1, 0, 1, 0]
# [1, 0, 1, 1]
# [1, 1, 0, 0]
# [1, 1, 0, 1]
# [1, 1, 1, 0]
# [1, 1, 1, 1]
'''n=4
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
# Viết chương trinh sinh tất cả các xâu nhị phân độ dài n cho trước.
# Ví dụ với n = 2 kết quả phải đưa ra 4 xâu sau: "00", "01", "10", "11".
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
# include <bits/stdc++.h>
using namespace std;

int n=2;
int a[1000];
void kaka(int k){
	if (k==n){
		for(int i=1; i<=n; i++){
			cout<<a[i];
		}
		cout<<endl;
	}else{
		for (int i=0;i<2; i++){
			a[k]=i;
			kaka(k+1);
		}
	}
	
}

int main(){
	kaka(0);
	return 0;
	
}
'''
# BÀI 3:
# Viết chương trình nhập số tự nhiên n và in ra tất cả các xâu ký tự là dãy ADN độ dài n.
# Dãy ADN là dãy chứa các ký tự "A", "C", "G" và "T".
# ví dụ 1:
# input: n=2
# output:
# AA
# AC
# AG
# AT
# CA
# CC
# CG
# CT
# GA
# GC
# GG
# GT
# TA
# TC
# TG
# TT
'''
n=2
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
# include <bits/stdc++.h>
using namespace std;

int n=2;
char a[] = {'A', 'C', 'G', 'T'};
char temp[100];
void kaka(int k){
	if (k==n){
		for (int i=0; i<n; i++){
			cout<< temp[i];
		}
		cout<<endl;
	}else{
		for (int i=0; i<4; i++){
			temp[k]= a[i];
			kaka(k+1);
		}
	}
}
int main(){
	kaka(0);
}
'''


# Cho trước số tự nhiên n, viết chương trình sinh và in ra tất cả các hoán vị của dãy [0, 1, ..., n-1].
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
createpermutation(0)		'''
'''
# include <bits/stdc++.h>
using namespace std;

int n=3;
int a[100];


bool check(int i,int k){
	for (int j=0; j<k; j++){
		if (a[j]==i){
			return false;
		}
	}
	return true;
}

void kaka(int k){
	if (k==n){
		for (int i=0; i<n; i++){
			cout<<a[i];
		}
		cout<<endl;
	}else{
		for (int i=0;i<n;i++){
			if(check(i,k)){
				a[k]=i;
				kaka(k+1);
			}
		}
	}
}

int main(){
	kaka(0);
}'''

# Cho trước dãy A bao gồm n số nguyên khác nhau từng đôi một.
# Viết chương trình sinh và in ra tất cả các hoán vị của dãy A
# ví dụ
# input: a=[4,2,7]
# output:
# [4, 2, 7]  
# [4, 7, 2]
# [2, 4, 7]
# [2, 7, 4]
# [7, 2, 4]
# [7, 4, 2]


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


# Cho trước số tự nhiên n. Viết chương trình sinh và in ra tất cả các tập con của tập hợp S = {0, 1, ..., n-1}.
# Ví dụ nếu n = 2 thì kết quả phải in ra dãy các tập hợp sau:
# set(), {0}, {1}, {0, 1}

# ví dụ 1:
# input: n-2   s={0,1}
# output:   {}, {0}, {1}, {0,1}

# ví dụ 2:
# input:  n=3  s={0,1,2}
# output:  {}, {0}, {1}, {2}, {0,1}, {0,2}, {1,2}, {0,1,2}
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
        
# Bài toán tổng con (Subset Sum Problem).
#  Cho trước dãy số bao gồm các số nguyên bất kỳ (có thể dương hoặc âm):  A = a1, a2, ..., an
# và hằng số T cho trước.
# Bài toán tổng con như sau: Cần tìm tất cả các dãy con:
# 1 ≤ i1 < i2 < ... < ik ≤ n 
# sao cho:
# ai1 + ai2 + ... + aik = T
# Hãy thiết kế thuật toán vét cạn quay lui để giải quyết bài toán trên.
# Ví dụ nếu A = [2, 4, 6, 8] và T = 8 thì sẽ có 2 nghiệm:
# 8 = 2 + 6
# 8 = 8       


'''def tohopchap(i, k):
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
            print(d)
            '''
'''
# include <bits/stdc++.h>
using namespace std;

int n;
long long k;
int s[21];
long long dem=0;

void kaka(int l, long long tong){
	if ( tong==k){
		dem+=1;
		return ;
	}
	if (l==n || tong >k){
		return ;
	}
	kaka(l+1, tong+s[l]);
	kaka(l+1, tong);
}
int main(){
	cin>>n>>k;
	for (int i=0; i<n; i++){
		cin>>s[i];
	}
	kaka(0,0);
	cout<<dem<<endl;
}
'''
            
#  cho một số nguyên dương n, tìm tất cả các cách phân tích thành tổng các số nguyên dương
# , các cách phân tính là hoán vị thì không tính
# ví dụ
# input:
# n=6
# output: 1+1+1+1+1+1;   1+1+1+1+2;  1+1+1+3;   1+1+4; 1+5; 2+2+2;  3+3 1+1+2+2;   1+2+3; 
#   2+4  ;  6+0

'''
#include <bits/stdc++.h>
using namespace std;

int n;
vector<int> res;

void kaka(int start, int n) {
    if (n == 0) {
        for (int i = 0; i < res.size(); i++) {
            if (i > 0) {
                cout << "+";
            }
            cout << res[i]; 
        }
        cout << endl;
        return;
    }
    
    for (int i = start; i <= n; i++) {
        res.push_back(i);
        kaka(i, n - i);
        res.pop_back();
    }
}

int main() {
    n = 6;
    kaka(1, n);
    return 0;
}
'''

############################################# FILE QUANLE#################################################

# Lý thuyết

# quay lui thường liên quan đến bài toán cấu hình

# X = [0]*100 
# def Try(i):
#     for j in ( khả năng 1, khả năng m):
#         X[i] = j
#         if(i == n):
#             result()
#         else: Try(i+1)



# BÀI TẬP



# sinh xâu nhị phân độ dài k
'''
k = int(input())

x = [0]*100

def Try(i):
    for j in range(0, 2):
        x[i] = j
        if(i == k):
            for h in range(1, k+1):
                print(x[h], end = "")
            print()
        else:
            Try(i+1)

Try(1)
'''
# Sinh tổ hợp
'''
n, k = map(int, input().split())

x = [0]*(100)

def Try(i):
    for j in range(x[i-1] + 1, n-k+i+1):
        x[i] = j
        if(i == k):
            for h in range(1, k+1):
                print(x[h], end = "")
            print()
        else:
            Try(i+1) 

Try(1)

CÁCH 2:

def to_hop(l,k):
    if k==0:
        ketqua.append(b.copy())
    else:
        for i in range(l,len(a)):
            b.append(a[i])
            to_hop(i+1,k-1)
            b.pop()
ketqua=[]
b=[]
a=[1,2,3]
k=2
to_hop(0,2)
print(ketqua)

'''


# In tất cả hoán vị
'''
n = int(input())

x = [0]*(11)
used = [False]*(11)

def Try(i):
    for j in range(1, n+1):
        if(used[j] == False):
            x[i] = j
            used[j] = True
            if(i == n):
                for i in range(1, n+1):
                    print(x[i], end = "")
                print()
            else: Try(i+1)

            used[j] = False

# Try(1)
'''


'''def check(i,k):
    for _ in range(k):
        if a[_]==i:
            return False
    return True

def hoan_vi(k):
    if k==n:
        print(a)
    else:
        for i in range(n):
            if check(i,k):
                a[k]=i
                hoan_vi(k+1)
n=2
a=[0,0]
hoan_vi(0)
        
'''

# bài 1:
# cách 1:
'''
def to_hop(l,k):
    global dem
    if k==0:
        if sum(b.copy())==s:
            dem+=1
    else:
        for i in range(l,n):
            b.append(a[i])
            to_hop(i+1,k-1)
            b.pop()
            
n,k,s=map(int,input().split())
dem=0
b=[]
a=list(range(1,n+1))
to_hop(0,k)
print(dem)

                
'''
# cách 2:
'''
n,k,s=map(int,input().split())
x=[0]*(100)

dap_an=0
def Try(i,start,su):
    global dap_an
    for j in range(start,n+1):
        x[i]=j
        if (i==k):
            if su+j==s:
                dap_an+=1
        else:
            Try(i+1,j+1,su+j)
Try(1,1,0)
print(dap_an)


'''

# bài ATM
'''
n, m = map(int, input().split())
x = [0]*(31)
res = 100
ok = False

a = [int(z) for z in input().split()]

def Try(sum, pos, i):
    global ok
    global res
    if(sum == m):
        ok = True
        res = min(res, i )
    
    for j in range(pos, n):
        if(sum + a[j] <= m):
            Try(sum + a[j], j + 1, i + 1)

Try(0, 0, 1)

if(ok):
    print(res)
else:
    print(-1)
'''
# chọn hành lý ( ĐỀ HUẾ)
'''
n, m = map(int, input().split())

w = [0]*(100) ; v = [0]*(100)
res = 0
tmp = 0
chi_so = ""

for i in range(1, n+1):
    w1, v1 = map(int, input().split())
    w[i] = w1; v[i] = v1

def Try(s, W, value, pos):
    global res; global tmp; global chi_so

    if(W <= m):
        if(value > res):
            res = value
            tmp = W 
            chi_so = s
    
    for j in range(pos, n+1):
        if(W + w[j] <= m):
            Try(s + str(j) + " ", W + w[j], value + v[j], j + 1)

Try("", 0, 0, 1)
print(res)
print(tmp)
print(chi_so)
'''
# dãy con tăng dần
'''
n=int(input())
a=[int(z) for z in input().split()]
ket_qua=[]
x=[0]*(23)

def Try(chi_so,start):
    if chi_so>=3:
        s=''
        for j in range(1,chi_so):
            s+=str(x[j])+' '
        ket_qua.append(s)
    for i in range(start,n):
        if a[i]>x[chi_so-1]:
            x[chi_so]=a[i]
            Try(chi_so+1,start+1)
Try(1,0)
for i in ket_qua:
    print(i)
'''





# BAI 1:
# Hoán vị của dãy a

'''
n=int(input())
a=list(range(1,n+1))
b=[0]*(n)
def check(i,k):
    for _ in range(k):
        if b[_]==a[i]:
            return False
    return True          
def Try(k):
    if k==n:
        print(''.join(map(str,b)))
    else:
        for i in range(n):
            if check(i,k):
                b[k]=a[i]
                Try(k+1)
Try(0)
'''

# BAI 2:
'''
n,s=map(int,input().split())
a=[int(i) for i in input().split()]
while (n>20) and (0>s>1000):
    n,s=map(int,input().split())
dem=0
def Try(start,tong):
    global dem
    if tong==s:
        dem+=1
    for i in range(start,n):
        if tong+a[i]<=s:
            Try(i+1,tong+a[i])
Try(0,0)
print(dem)

BAI 3
n=int(input())
res=[]
def Try(s,l,r):
    if len(s)==2*n:
        res.append(s)
        return
    if l<n:
        Try(s+ '(', l+1, r)
    if r<l:
        Try(s+')',l,r+1)
Try('',0,0)
print(len(res))
for i in res:
    print(i)
'''
# BAI 4
'''
n=int(input())
dem=0
def thap_ha_noi(n,dau,giua,cuoi):
    global dem
    if n==1:
        print( dau,'',cuoi)
        dem+=1
        return 
    else:
        thap_ha_noi(n-1,dau,cuoi,giua)
        print(dau,'',cuoi)
        dem+=1
        thap_ha_noi(n-1,giua,dau,cuoi)

thap_ha_noi(n,'1','2','3')
print(dem)
'''




















    







