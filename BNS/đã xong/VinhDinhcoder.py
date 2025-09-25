# https://vinhdinhcoder.net/problem/findk1
'''
n, k = map(int, input().split())
a = sorted(int(i) for i in input().split())

def bns(k):
    l, r = 0, n - 1
    while l <= r:
        mid = (l + r) // 2
        if a[mid] == k:
            return True
        elif a[mid] < k:
            l = mid + 1
        else:
            r = mid - 1
    return False

print("YES" if bns(k) else "NO")
'''
'''
#include <bits/stdc++.h>
using namespace std;

string bns(int a[], int n, int x) {
    int l = 0;
    int r = n - 1;
    while (l <= r) {
        int mid = (r+l) / 2; 
        if (a[mid] == x) {
            return "YES";
        } else if (a[mid] < x) {
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }
    return "NO";
}

int main() {
	freopen("findk1.inp", "r" , stdin);
    freopen("findk1.out", "w", stdout);
    int n, k;
    cin >> n >> k;
    int a[n];
    for (int i = 0; i < n; i++) { 
        cin >> a[i];
    }
    sort(a,a+n);
    cout << bns(a, n, k);
}
'''
#https://vinhdinhcoder.net/problem/vdtk2
'''
# include <bits/stdc++.h>
using namespace std;


bool check( string a[], int n, string kaka){
	for ( int j=1; j<= n; j++){
		if (a[j]== kaka){
			return true;	
		}
	}
	return false;
}
int main(){
	freopen("stdin.inp", "r" , stdin);
    freopen("stdout.out", "w", stdout);
    string x;
    string a[100001];
    int i=0;
    while (cin>> x) {
        a[i] = x;
        i+=1;
        if (cin.peek() == '\n') break; 
    }
    int n;
	cin>> n;
	for (int i=1; i<= n; i++){
		string kaka;
		cin>>kaka;
		if ( check(a,n, kaka)) {
			cout<<"KHONG"<<endl;
		}else{
			cout<<"CO"<<endl;
		}
	}

}

'''
#https://vinhdinhcoder.net/problem/findab
'''
fin= open( 'findab.inp', 'r')
fout= open('findab.out', 'w')
n= int(fin.readline())
a=  [int(x) for x in fin.readline().split() if x.strip() != '']
b= [int(x) for x in fin.readline().split() if x.strip() != '']

c=a+b
fout.write(str(n*2- len(set(c))))
'''
'''
def bns( x):
    l, r = 0, n - 1
    while l <= r:
        mid = (l + r) // 2
        if b[mid] == x:
            return True
        elif b[mid] < x:
            l = mid + 1
        else:
            r = mid - 1
    return False

fin = open('findab.inp', 'r')
fout = open('findab.out', 'w')

n = int(fin.readline().strip())

a = [int(x) for x in fin.readline().split() if x.strip() != '']
b = [int(x) for x in fin.readline().split() if x.strip() != '']

b.sort()

dem = 0
for i in a:
    if bns( i):
        dem += 1

fout.write(str(dem) + '\n')
'''
#https://vinhdinhcoder.net/problem/findk2
'''
# include <bits/stdc++.h>
using namespace std;


bool check(  vector<string>a, int n, string kaka){
	for ( int j=1; j<= n; j++){
		if (a[j]== kaka){
			return true;	
		}
	}
	return false;
}
int main(){
	freopen("stdin.inp", "r" , stdin);
    freopen("stdout.out", "w", stdout);
    string x;
    vector<string> a;
    while (cin>> x) {
        a.push_back(x);
        if (cin.peek() == '\n') break; 
    }
    string kaka;
    cin>>kaka;
	if (check( a,a.size(),kaka ) ){
		cout<<"KHONG";
	}else{
		cout<<"CO";
	}

}
'''
#https://vinhdinhcoder.net/problem/trungthu
'''
fin= open('trungthu.inp', 'r')
fout= open('trungthu.out','w')
line1= list(fin.readline().split())
n= int(line1[0])
k= int(line1[1])
a= [ int(i) for i in fin.readline().split()]

a.sort()
def bns(x):
    l=0
    r= n-1
    while (l<= r):
        mid= (l+r)//2
        if  x>a[mid]:
            l= mid+1
        else:
            r= mid-1
    return a[mid]
    

ma=-10000000
for i in a:
    if  (k-i)>=0:
       ma= max( ma, i+ bns(k-i))
fout.write(str(ma))
'''
'''#include <bits/stdc++.h>
using namespace std;

int bns(int a[], int x, int kaka, int n) {
    int l = 0;
    int r = n - 1;
    int best = -1; 

    while (l <= r) {
        int mid = (l + r) / 2;
        if (a[mid] <= x) {
            if (mid != kaka) {
                best = mid; 
            }
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }
    return best; 
}

int main() {
    freopen("trungthu.inp", "r", stdin);
    freopen("trungthu.out", "w", stdout);

    int n, k;
    cin >> n >> k;
    int a[n];
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }

    sort(a, a + n); 

    int ma = -1;
    for (int i = 0; i < n; i++) {
        if (k - a[i] > 0) {
            int temp = bns(a, k - a[i], i, n); 
            if (temp != -1) { 
                ma = max(ma, a[i] + a[temp]); 
            }
        }
    }

    cout << ma << endl;
    return 0;
}

'''
#https://vinhdinhcoder.net/problem/findhorse
'''
fin= open('findhorse.inp', 'r')
fout= open('findhorse.out', 'w')

n = int(fin.readline().strip())
a = [int(i) for i in fin.readline().split()]
b = [int(i) for i in fin.readline().split()]

b.sort()
a.sort()
i=0
j= n-1
res=[]
while (i<n):
    if a[i] <= b[j]:
        j-=1
    else:
        res.append( j+1)
        i+=1
        j= n-1
fout.write(' '.join(map( str,(res))))
'''
'''
#include <bits/stdc++.h>
using namespace std;




int main() {
    freopen("findhorse.inp", "r", stdin);
    freopen("findhorse.out", "w", stdout);
    int n;
    cin>>n;
    int a[n], b[n];
    for ( int i=0; i<n;i++){
    	cin>>a[i];
	}
	for ( int i=0; i<n;i++){
    	cin>>b[i];
	}
	sort( a,a+n);
	sort( b, b+n);
	string res="";
	int i=0;
	int j=n-1; 
	while( (i<n) && (j>=0 )){
		if (a[i]<= b[j]){
			j-=1;
		}else{
			stringstream ss;
            ss << (j + 1);
            res += ss.str() + " ";
			i+=1;
			j=n-1; 
		}
	}
	cout<<res;
}

'''
#https://vinhdinhcoder.net/problem/contestthcsep1_c
'''
fin= open('stdin.inp', 'r')
fout= open('stdout.out','w')
t= int(fin.readline())
for i in range(t):
    n= int(fin.readline())
    res=0
    res+= (n//7)

    n= str(n)
    if int(n)>20:
        if int(n)>= int(n[0]+str(7)):
            res+= int(n[0])-1+1
        else:
            res+= int(n[0])-1
    else:
        if int(n)>10:
            res+=1+1

    fout.write(str(int (n)+res)+" \n")
''' 
# https://vinhdinhcoder.net/problem/muahang
'''
#include <bits/stdc++.h>
using namespace std;

bool check( int mid, int k, int n, int a[]){
	int res=0;
	for (int i=0; i<n; i++){
		if ( a[i]>= mid){
			res+= mid;
		}else{
			res+=a[i];
		}
	}
	return (res>= k);
}
int main() {
    freopen("muahang.inp", "r", stdin);
    freopen("muahang.out", "w", stdout);
    int n, k;
    int a[n];
    cin>>n>>k;
    for ( int i=0; i<n; i++ ){
    	cin>>a[i];
	} 
	int l= 1;
	int r=*max_element(a, a+n);
	int mid=0;
	while (l<=r){
		mid= (l+r)/2;
		if (check(mid,k,n,a)){
			r= mid-1;
		}else{
			l=mid+1;
		}
	}
	if (r== *max_element(a, a+n)){
		cout<<-1;
	}else{
		cout<<l;
	}
}
'''
'''
fin=open('muahang.inp', 'r')
fout= open('muahang.out','w')
line1= list(fin.readline().split())
n= int(line1[0])
s= int(line1[1])
a=[int(i) for i in fin.readline().split()]
max_x=max(a)
def check(x):
    summ=0
    for i in a:# 30 50 60
        if i>=x:
            summ+=x
        else:
            summ+=i
    return summ>=s
l=1
r=max_x
while (l<=r):
    mid=(l+r)//2
    if ( check(mid)):
        r = mid-1
    else:
        l = mid+1
if r==max_x:
    fout.write(str(-1))
else:
    fout.write(str(l))
    '''
# https://vinhdinhcoder.net/problem/catday
'''
fin = open("catday.inp", "r")
fout= open("catday.out", "w")
line1= list( fin.readline().split())
n=int(line1[0])
k= int(line1[1])
a=  fin.readline().split()
b= [ int(i[0]) for i in a]
def check(mid):
    res=0
    for i in b:
        res+= (i//mid)
    return res

x= str(min(a))
l=1
r= int(x[0])
while (r>= l):
    mid= (r+l)//2
    if (check(mid)>=k):
        l= mid+1
    else:
        r= mid-1
fout.write( str(r)+ "0"* ( len(a[0])-1) )
'''
# https://vinhdinhcoder.net/problem/xeptrung
'''
fin= open("xeptrung.inp", "r")
fout= open("xeptrung.out", 'w')
line1= fin.readline().split()
n= int(line1[0])
k= int(line1[1])

a= [ int(i) for i in fin.readline().split()]

def check(mid):
    dem=1
    tam=0
    for i in a:
        if tam+i<= mid:
            tam+=i
        else:
            dem+=1
            tam=i
    return dem<= k
l=1
r= sum(a)
while (l<=r):
    mid= (l+r)//2
    if (check(mid)):
        r= mid-1
    else:
        l=mid+1
fout.write(str(l))
'''
'''
#include <bits/stdc++.h>
using namespace std;

bool check( int a[], int mid, int n, int k){
	int tam=0;
	int dem=1;
	for (int i=0; i< n; i++){
		if ( tam+a[i]<= mid){
			tam+=a[i];
		}else{
			dem+=1;
			tam=a[i];
		}
	}
	return dem<=k;
}

int main() {
    freopen("xeptrung.inp", "r", stdin);
    freopen("xeptrung.out", "w", stdout);
    int n, k;
    cin>>n>>k;
    int a[n];
    int summ=0;
    for (int i=0; i<n; i++){
    	cin>>a[i];
    	summ+=a[i];
	}
	int l=1;
	int r= summ;
	while( l<= r){
		int mid=0;
		mid= (l+r)/2;
		if (check(a,mid,n,k)){
			r= mid-1;
		}else{
			l= mid+1;
		}
	}
	cout<<r;
}
'''