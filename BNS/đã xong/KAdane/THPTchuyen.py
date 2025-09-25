#https://thptchuyen.ntucoder.net/Problem/Details/4607
'''
# include <bits/stdc++.h>
using namespace std;

int main(){
	int n,t;
	cin>>n;
	cin>>t;
	int a[n];
	for (int i=0; i<n; i++){
		a[i]= pow(i+1,2)+1;
	}
	for (int i =1; i<= t; i++){
		int x;
		cin>>x;
		int l=0;
		int r= n-1;
		int ans=0;
		while (l<= r){
			int mid=0;
			mid= (l+r)/2;
			if ( a[mid]>= x){
				ans= a[mid];
				r= mid-1;
			}else{
				l= mid+1;
			}
		}
		cout<<ans<<endl;
	}

}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/4608
'''
# include <bits/stdc++.h>
using namespace std;

int main() {
    int n, t;
    cin >> n; 
    int a[n];
    
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    
    cin >> t; 
    
    for (int i = 0; i < t; i++) {
        int x;
        cin >> x; 
        
        int l = 0, r = n - 1;
        bool found = false;
        
        while (l <= r) {
            int mid = (l + r) / 2;
            
            if (a[mid] == x) {
                found = true;
                break;
            } else if (a[mid] < x) {
                l = mid + 1;
            } else {
                r = mid - 1;
            }
        }
        
        if (found) {
            cout << "Y" << endl;
        } else {
            cout << "N" << endl;
        }
    }
    
    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/4630
'''
n,k= map(int, input().split())
a=[]
for i in range(n):
    a.append(input())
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
print(str(r)+ "0"* ( len(a[0])-1) )
    '''
#https://thptchuyen.ntucoder.net/Problem/Details/4609
'''
# include <bits/stdc++.h>
using namespace std;

int main(){
	int n;
	cin>>n;
	int a[n];
	for (int i=0; i<n; i++){
		cin>> a[i];
	}
	int t;
	cin>>t;
	for( int i=1; i<= t; i++){
		int x;
		cin>>x;
		int l= 0;
		int r= n-1;
		int mid=0;
		int res=0;
		while (l<=r){
			mid=( l+r)/2;
			if ( a[mid]<=x){
				res=a[mid];
				l= mid+1;
			}else{
				r= mid-1;
			}
		}
		cout<<res<<endl;
	}
}
'''
#https://thptchuyen.ntucoder.net/Problem/Details/8568
'''
# include <bits/stdc++.h>
using namespace std;


bool check( int x, int a[], int n, int kaka){
	int l= 0;
	int r= n-1;
	int mid=0;
	while (l<=r){
		mid= (l+r)/2;
		if  ( (a[mid]+ a[kaka]== x) &&(kaka>mid)) {
			return true;
		}else if (a[mid]+a[kaka]<x){
			l= mid+1;
		}else{
			r= mid-1;
		}
	}
	return false;
}
int main(){
	int n;
	cin>>n;
	int a[n];
	for (int i=0; i<n; i++){
		cin>>a[i];
	}
	sort( a, a+n);
	int x;
	cin>>x;
	int dem=0;
	for ( int i=0; i<n; i++){
		if (check(x,a,n,i)) {
			dem+=1;
		}
	}
	cout<<dem;
}
    '''
    
#https://thptchuyen.ntucoder.net/Submission/Mine/9789
'''
#include <bits/stdc++.h>
using namespace std;

bool check(int a[], int n, int mid, int k) {
    long long res = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] > mid) {
            res += a[i] - mid;
        }
    }
    return res >= k;
}

int main() {
	ios_base::sync_with_stdio(NULL);
	cin.tie(NULL);
	cout.tie(NULL);
    int n, k;
    cin >> n >> k;
    int a[n];
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }

    int l = 0;
    int r = *max_element(a, a + n);
    int ans = 0;

    while (l <= r) {
        int mid = (r + l) / 2;
        if (check(a, n, mid, k)) {
            ans = mid; 
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }
    cout << ans << endl;
    return 0;
}
    '''
    
# https://thptchuyen.ntucoder.net/Problem/Details/8572
''' 
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    cin >> n;
    int a[n];
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    sort(a, a + n);

    int q;
    cin >> q;
    while (q--) {
        int x;
        cin >> x;
        
        int l = 0, r = n - 1;
        int res = 1000000000;
        
        while (l <= r) {
            int mid = (l + r) / 2;
            res = min(res, abs(a[mid] - x));
            
            if (a[mid] < x) {
                l = mid + 1;
            } else {
                r = mid - 1;
            }
        }

        cout << res<<endl ;
    }

    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/7022
'''   
n,k= map(int,input().split())
a=[ int(i) for i in input().split()]
a.sort(reverse=True)
res=(abs(a[0]-1))*2
for i in range(k,n,k):
    res+=(abs(a[i]-1))*2
print(res)
'''
# https://thptchuyen.ntucoder.net/Problem/Details/8539
'''  
n,k= map(int,input().split())
print( k+  (k//n)+ ((k+  (k//n))//n)- ( (k//n))  )  
'''
# https://thptchuyen.ntucoder.net/Problem/Details/4629
'''    
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);
    
    int m,n,k;
	cin>>m>>n>>k;
	int a[m*n];
	int kaka=0;
	for ( int i=1; i<= m; i++){
		for (int j= 1; j<= n; j++){
			a[kaka]=i*j;
			kaka+=1;
		}
	}
	sort(a,a+(m*n));

	cout<<a[k-1];
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/8569

'''
# include <bits/stdc++.h>
using namespace std;

int bns(int a[], int n){
	int res=0;
	sort(a,a+n);
	for (int i=0; i<n-2; i++){
		for (int j=i+1; j<n-1; j++){
			int l=j+1;
			int r= n-1;
			int k=j;
			while( l<= r){
				int mid= (l+r)/2;
				if (a[i]+a[j]>a[mid]){
					k= mid;
					l=mid+1;
				}else{
					r=mid-1;
				}
			}
			res+=(k-j);
		}
	}
	return res;
}

int main(){
	ios_base::sync_with_stdio(false); 
    cin.tie(NULL);
    cout.tie(NULL);
    
    int n;
    cin>>n;
    int a[n];
    for (int i=0; i<n; i++){
    	cin>>a[i];
	}
	
	cout<<bns(a,n)<<endl;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/4610
'''
	
	
	
import bisect

def main(a, b, k):

    
    a.sort()
    b.sort()
    
    dem = 0   
    for i in b:
        if i != 0 and k % i == 0:
            x = k // i
            l = bisect.bisect_left(a, x)
            r = bisect.bisect_right(a, x)
            dem += (r - l)
    
    return dem

m,n,k=map(int, input().split())
a=[int (i) for i in input().split()]
b=[ int (i) for i in input().split()]
print(main(a,b,k))
'''
#https://thptchuyen.ntucoder.net/Problem/Details/4599
'''
#include <bits/stdc++.h>
using namespace std;

long long dem(long long n) {
    long long dem = 0;
    long long i = 5;
    while (n >= i) {
        dem += n / i;
        i *= 5;
    }
    return dem;
}

long long bns(long long n) {
    long long l = 0;
    long long r = 5 * n;
    long long mid = 0;
    while (l <= r) {
        mid = (l + r) / 2;
        if (dem(mid) >= n) {
            r = mid - 1;
        } else {
            l = mid + 1;
        }
    }
    return l;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int t;
    cin >> t;
    for (int i=1; i<= t; i++){
		long long n;
		cin>> n;
		cout<<bns(n)<<endl;
	}
    
    return 0;
}'''
# https://thptchuyen.ntucoder.net/Problem/Details/8570
'''
#include <bits/stdc++.h>
using namespace std;

// Hàm f(n) = n^3 - 2n + 5
long long f(long long n) {
    return n*n*n - 2*n + 5;
}



long long find_n(long long K) {
    long long l = 1, r = 1000000; 
    while (l < r) {
        long long mid = (r+l) / 2;
        if (f(mid) < K) {
            l = mid + 1;
        } else {
            r = mid;
        }
    }
    if (f(l) == K) return l;
    return -1;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int Q;
    cin >> Q;
    for (int i = 0; i < Q; ++i) {
        long long K;
        cin >> K;
        cout<< find_n(K)<<endl;
   	}
    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/9952
''' 
#include <bits/stdc++.h>
using namespace std;

bool check(int a[], int m, int n, int mid) {
    int dem = 0;
    for (int i = 0; i < m; i++) {
        dem += (a[i] + mid - 1) / mid;
        if (dem > n) {
            return false;
        }
    }
    return true;
}

int bns(int a[], int m, int n) {
    int l = 1;
    int r = *max_element(a, a + m);
    int mid;
    while (l < r) {
        mid = (l + r) / 2;
        if (check(a, m, n, mid)) {
            r = mid;
        } else {
            l = mid + 1;
        }
    }
    return l;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n, m;
    cin >> n >> m;
    int a[m];
    for (int i = 0; i < m; i++) {
        cin >> a[i];
    }
    cout << bns(a, m, n) << endl;

    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/8471
''''
#include <bits/stdc++.h>
using namespace std;

bool check( int mid, int a[], int n, int c){
	int dem=1;
	int temp=a[0];
	for (int i=1; i<=n; i++){
		if (a[i] - temp >= mid) {
			dem+=1;
			temp= a[i];
			if (dem== c){
				return true;
			}
		}
	}
	return false;
}
int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n, c;
    cin>>n>>c;
    int a[n];
    for (int i=0; i<n; i++){
    	cin>>a[i];
	}
	sort(a,a+n);
	int l=0;
	int r= a[n-1] - a[0];
	int res=0;
	int mid;
	while (l<=r){
		mid= (l+r)/2;
		if (check(mid,a,n,c)){
			res=mid;
			l= mid+1;
		}else{
			r= mid-1;
		}
	}
	cout<<res;
}
'''