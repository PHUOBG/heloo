

# Tìm kím nhị phân số thực
# 1E-10  -> 0
# mid = (l + r) / 2.0;
# int -> double



######################### IN RA L ######################



	# 	if (check( mid) >= n){
	# 		r= mid-1;
	# 	}else{
	# 		l= mid+1;
	# 	}
	# }
	
	# return l;
 
 
# Log (n)

#  KADANE : tìm  tổng dãy con có tổng lớn nhất
'''   
# include <bits/stdc++.h>
using namespace std;


int n;
int a[1001],f[1001];


int main(){
	
	cin>> n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+ a[i];
	}
	
	int mi=1e8, ma= -1e8;
	
	for ( int i=1; i<= n; i++){
		
		ma=max( { ma, f[i]- mi, a[i] });
		mi= min(f[i], mi);
		
	}
	
	cout<< ma;
}
'''








#  Lý thuyết tìm kiếm nhị phân trên mảng số THỰC
# 1E-10  -> 0


'''  
#include<bits/stdc++.h>
using namespace std;


// Sai số tuyệt đối ( e )
bool check(double  x){
    // xử lý

    return true; // hoặc false tùy theo logic
}

int main(){
    double l = bừa, r = bừa;
    
    while(r - l >= 1E-10){
        double mid = (l + r) / 2.0;

        if(check(mid)){
            r = mid;
        }
        else{
            l = mid;
        }
    }

    // check 1 lần nữa

}'''




#################################### THPT CHUYEN ######################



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



# *min_element()

'''
#include <bits/stdc++.h>
using namespace std;

int n, k;
int a[100001];

bool check(int x) {
    int tong = 0;
    for (int i = 1; i <= n; i++) {
        tong += a[i] / x;
    }
    return tong >= k; 
}

int main() {
    cin >> n >> k;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    int ans = 0;
    int x = *min_element(a + 1, a + n + 1);

    int l = 1;
    int r = x;

    while (l <= r) {
        int mid = (l + r) / 2;

        if (check(mid)) {
            ans = mid; 
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }

    cout << ans << endl;
}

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


#  https://thptchuyen.ntucoder.net/Problem/Details/8568


'''  
# include <bits/stdc++.h>
using namespace std;

int n,s;
int a[100001];


bool check( int x){
	int l= 1;
	int r= n;
	while ( l<= r){
		int mid= (l+r)/2;
		
		if ( a[mid]+ a[x]== s   && x>  mid  )  {
			return true;
		}else if ( a[mid]+ a[x]>s){
			r= mid-1;
		}else{
			l= mid+1;
		}
	}
	return false;
}

int main(){
	
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	cin>> s;
	
	sort(a+1, a+n+1);
	
	int dem=0;
	
	for ( int i=1; i<= n; i++){
		if (check(i)){
			dem+=1;
		}
	}
	
	cout<< dem<<endl;
}
'''

#  https://thptchuyen.ntucoder.net/Submission/Mine/9789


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

#  https://thptchuyen.ntucoder.net/Problem/Details/8572


'''   
# include <bits/stdc++.h>
using namespace std;


int n;
int a[100001];

int q;

int main(){
	cin>> n;
	for (int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	sort( a+1,a+n+1);
	
	
	cin>> q;
	int x;
	for ( int i=1;i<= q; i++){
		cin>> x;
		
		int res=1e8;
		
		int l= 1;
		int r= n;
		
		while ( l<= r){
			int mid = ( l+r)/2;
			
			res= min( res,  abs(a[mid]- x) )     ;
			
			if ( a[mid]<x){
				l= mid+1;
			}else{
				r= mid-1;
			}
		}
		
		cout<< res<<endl;
		
	}
}



'''


#  https://thptchuyen.ntucoder.net/Problem/Details/7022

'''   
# include <bits/stdc++.h>
using namespace std;


int n, k;
int a[2001];


int main(){
	cin>> n>>k;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	sort( a+1, a+n+1);
	
	int res=0;
	int i=n;
	while ( i>=1 ){
		res+= ( a[i]  -1)*2;
		i-= k;
	}
	cout<< res<<endl;
	
}
'''  

#   https://thptchuyen.ntucoder.net/Problem/Details/8539

'''    
# include <bits/stdc++.h>
using namespace std;


int n, k;



int main(){
	cin>> n>>k;
	
	int ans=0;
	int res=0;
	
	ans= k+ k/n; 
	res=(ans/n)- ( k/n);
		
	int kaka=ans;
	while ( res!=0){
		ans= kaka+ res;  
		res=(ans/n)- ( kaka/n);
		
		
	}
	cout<<ans<<endl;
}
'''  

'''  
n,k= map(int,input().split())
print( k+  (k//n)+ ((k+  (k//n))//n)- ( (k//n))  )  
'''


#  https://thptchuyen.ntucoder.net/Problem/Details/8569

  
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

# include <bits/stdc++.h>
using namespace std;

int n;
int a[200001];



int main(){
	
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	sort( a+1, a+n+1);
	
	
	int res=1;
	int dem=0;
	for ( int i= n; i>=0; i--){
		if ( a[i]== a[i+1] && dem<2 ){
			res*= a[i];
			dem+=1;
	    }
	}
	if ( res==1){
		cout<< 0;
	}else{
		cout<< res<<endl;
	
	}
	
	
	
}


'''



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


#  https://thptchuyen.ntucoder.net/Problem/Details/4599


'''   
# include <bits/stdc++.h>
using namespace std;
# define int long long
int n;
int x;
bool check( int mid){
	
	int tong=0;
	int i=5;
	while ( mid>=i){
		tong+= mid/i;
		i*=5;
	}
	
	return (tong>=x);
}


signed main(){
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
	cin>>  n;
	for ( int i=1; i<= n; i++){
		
		cin>> x;
		
		int l= 1; 
		int r= 5*x;
		while ( l<= r){
			
			int mid=(l+r)/2;
			
			if (check( mid) ){
				r= mid-1;
			}else{
				l= mid+1;
			}
		}
		
		cout<< l<<endl;
		
				
	}
}

'''


# https://thptchuyen.ntucoder.net/Problem/Details/8570
'''

#include <bits/stdc++.h>
using namespace std;


int bns(int n, int a[], int x){
	int l= 0;
	int r= n-1;
	int mid;
	while (l<=r){
		mid= (l+r)/2;
		if (a[mid]<= x){
			l= mid+1;
		}else{
			r= mid-1;
		}
	}
	return l;
}
int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int n;
    cin>>n;
    int a[n];
    for (int i=0; i< n;i++ ){
    	cin>> a[i];
	}
	int q;
	cin>>q;
	sort( a, a+n);
	for (int i=1; i<= q; i++){
		int x;
		cin>>x;
		cout<<bns(n,a,x)<<endl;
	}
}
    
'''


# https://thptchuyen.ntucoder.net/Problem/Details/9952


'''    
# include <bits/stdc++.h>
using namespace std;

# define int long long

int n, m;
int a[100001];

int hehe( int x){
	
	int tong=0;
	for ( int i=1; i<= m; i++){
		tong+= (a[i]+x-1)/ x;
	}
	return tong;
}


signed main(){
	
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
	cin>> n>>m;
	for ( int i=1;i<= m; i++){
		cin>> a[i];
	}
	
	int l=1;
	int r=*max_element( a+1, a+m+1);
	
	while ( l<= r){
		int mid= (l+r)/2;
		if (hehe(mid)<=  n ){
			r= mid-1;
		}else{
			l= mid+1;
		}
	}
	cout<< l<< endl;
	
	
	
	
}
'''

#  https://thptchuyen.ntucoder.net/Problem/Details/8471


'''


# include <bits/stdc++.h>
using namespace std;

int n,m;
int a[100001];

int check( int x){
	
	int dem=1;
	int temp= a[1];
	for ( int i=2; i<= n; i++){
		
		if ( a[i]- temp >= x ){
			temp= a[i];
			dem+=1;
			if  ( dem== m){
				return true;
		}
		}
		
	}
	return false;
}

int main(){
	
	cin>>n>>m;
	
	for ( int i=1 ; i <= n; i++){
		cin>> a[i];
	}
	
	
	sort( a+1, a+n+1);
	
	int l=0;
	int r= a[n]- a[1];
	int res=0;
	while ( l<= r){
		int mid= ( l+r)/2;
		
		
		if ( check( mid) ){
			res= mid;
			l= mid+1;
		}else{
			r= mid-1;
		}
	}

	cout<< res<<endl;		
}


'''
####################################### CHUA CODE

# https://vinhdinhcoder.net/problem/trungthu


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
''' 
# include <bits/stdc++.h>
using namespace std;


int n, s;

int a[1000001];

int bns( int x){
	int l=x+1;
	
	int r= n;
	int res=-1;
	while ( l<= r){
		int mid= (l+r)/2;
		
		if (a[x]+ a[mid] <= s){
			res= a[x]+ a[mid];
			l= mid+1;
		}else{
			r= mid-1;
		}
	}
	
	return res;
}


int main(){
	cin>> n>>s;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	sort(a+1,a+n+1);
	
	int ans=-1;
	for ( int i=1; i<= n; i++){
		
		ans= max( ans, bns( i));
		
	}
	
	cout<< ans<<endl;
	
	
	
}



'''


#https://vinhdinhcoder.net/problem/findhorse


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


# https://vinhdinhcoder.net/problem/xeptrung
'''  
# include <bits/stdc++.h>
using namespace std;

int n,k;
int a[10001];

bool check( int x){
	
	int res=0;
	int dem=1;
	for ( int i=1; i<= n; i++){
		if ( res+ a[i]<= x){
			res+=a[i];

		}else{
			res=a[i];
			dem+=1;
		}
		
	}
	return (dem<= k) ;
}

int main(){
	cin>> n>> k;
	int su=0;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		su+=a[i];
	}
	

	
	int l= 1;
	int r=su;
	
	while ( l<= r){
		int mid= (l+r)/2;
		
		if (check(mid)){
			r= mid-1;
		}else{
			l= mid+1;
		}
	}
	
	cout<< l<<endl;
	
}
'''