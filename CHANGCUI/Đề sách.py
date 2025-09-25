# bài 3 đề 1

'''  
#include <bits/stdc++.h>
using namespace std;

const int N= 100;
int n, m;
int a[N+3][N+3];
int dp[N+3][N+3];
int path[N+3][N+3];


int main() {
    cin >> n >> m;
    
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            cin >> a[i][j];
        }
    }
    
    for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= m; j++) {
            dp[i][j] = 1000000000;
        }
    }

    for (int j = 1; j <= m; j++) {
        dp[0][j] = 0; 
    }

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            for (int k = 0; k <= i; k++) {
                if (dp[i][j] > dp[i - k][j - 1] + a[k][j]) {
                    dp[i][j] = dp[i - k][j - 1] + a[k][j];
                    path[i][j]= k;
                }
            }
        }
    }

    int x = 1000000;
    int jj=0;
    for (int j = 1; j <= m; j++) {
        if (dp[n][j] < x) {
            x = dp[n][j];
            jj= j;
        }
    }
	cout<<x<<endl;
	
	vector<int> pr( m+1, 0);
	int kaka=n;
	for ( int p= jj; p>0; p--){
		pr[p]=( path[kaka][p]);
		kaka-= path[kaka][p]  ;
	}
	for ( int i=1; i<= m; i++){
		cout<< pr[i]<<endl;
	}
	
    return 0;
}
'''

# 5 4
# 31 10 1 1
# 1 31 12 13
# 4 10 31 1
# 6 1 20 19
# 10 5 10 10



# bài 4 đề 2




# bài 3 đề 3

'''
# include <bits/stdc++.h>
using namespace std;

int n,k;
int a[1000001];
int f[1000001];
int main(){
	cin>> n>>k;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	for ( int i=1; i<=n; i++){
		f[i]= f[i-1]+ a[i];
	}
	
	int res=0;
	for ( int i=1; i<= n; i++){
		if ( f[i]%k +k ==0 ){
			res+=1;
		}
	}
	cout<<res<<endl;
	

}
''' 



#  bài 4 đề 3
'''   
# include <bits/stdc++.h>
using namespace std;

int n;
int w[5*100001], v[5*100001];
int dp[5* 100001];

int main(){
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> v[i]>>w[i];
	}
	int res=0;
	for (int i =1; i<= n; i++){
		dp[i]= w[i];
		for ( int j=1; j< i; j++){
			if ( v[j]< v[i]){
				dp[i]= max( dp[i], dp[j]+ w[i]);
			}
		}
		res= max( res, dp[i]);
	}
	
	cout<<res;
}
'''
# 5
# 5 15
# 3 5
# 4 7
# 5 1
# 2 8


# bài 3 đề 4
''' 
#include <bits/stdc++.h>
using namespace std;

int n, k;
int a[100001];
int res;

int main(){
    cin >> n >> k;
    map<int, int> f;

    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    sort(a + 1, a + n + 1);
    for (int i = 1; i <= n; i++) {
        if (a[i] > k) {
            res += f[a[i] - k];
        }
        f[a[i]] += 1;
    }
    cout << res << endl;
    return 0;
}

'''
# 6 2
# 3 5 5 5 7 10



# bài 4 đề 4
'''   
# include <bits/stdc++.h>
using namespace std;

int n;
int a[1001];
int b[1001];
int dp[1001][1001];
int res;

int main(){
	cin>> n;
	for ( int i=1; i<= n;i++){
		cin>> a[i]>> b[i];
		
		dp[i][0]=0;
		dp[0][i]=0;
	}
	
	for ( int i=1; i<= n; i++){	
		for ( int j=1; j<= n; j++){
			if ( a[i]==-1 && b[j]==-1){
				dp[i][j]= max( dp[i-1][j], dp[i][j-1]);	
			}else{
				dp[i][j]= dp[i-1][j-1]+1;
			}
		}		
	}
	cout<< dp[n][n]<<endl;
	
}
'''


#  bài 4 đề 5

'''   
# include <bits/stdc++.h>
using namespace std;

int n;
int a[5*100001];
map <int, int> m;
int f[5*100002];
int res=-1000000;



int main(){
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		m[a[i]]= -1;
	}
	
	for ( int i=1; i<= n; i++){
		f[i] = f[i-1]+ a[i];
	}
	
	for ( int i=1; i<= n; i++){
		if ( m[a[i]]!=-1){
			res= max( res,  f[i] -  f[ m[a[i]] -1  ]  ); 
		}else{
			m[a[i]]= i;
		}
	}
	cout<<res<<endl;
}
'''

# 6
# 2 2 2 3 10 3


# bài 3 đề 6
'''  
# include <bits/stdc++.h>
using namespace std;

int n, m;
int a[1000001];
int f[1000001];
int res;




int main(){
	cin>>n>>m;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+ a[i];
	}
	
	for ( int i=1; i<= n; i++){
		int x= lower_bound(f, f+i, f[i]-m  )  -f;
		res+= i- x;
		
	}
	
	cout<< res<<endl;
}
'''
# 6 10
# 1 2 7 10 15 5


# bài 4 đề 6




# bài 1 đề 7
'''
#include <bits/stdc++.h>
using namespace std;



long long a[1005],b[1005];
long long c[100005];
int n,m;

vector<int> kaka(long long *a,long long *b,int n,int m) {
    vector<int>res(3,-1); 
    res[0]=0; 

    for (int i=n; i>0;i--) {
        map<long long,int> ma;
        for (int j= 1; j<= n-i+ 1; j++) {
            long long v= a[j+i- 1]- a[j- 1];
            ma.insert({v, j});
        }
        for (int j= 1; j<= m - i+1;j++) {
            long long u= b[j + i-1] - b[j- 1];
            auto x= ma.find(u);
            if (x != ma.end()) {
                res[0]=i; 
                res[1]=x->second; 
                res[2]=j; 
                return res;
            }
        }
    }
    return res;
}

int main() {
    c[0]= 1;
    for (int i= 1; i<= 100000;i++) {
        c[i]= c[i - 1]*317;
    }

    cin>> n;
    for (int i= 1; i<= n; i++) {
        int x;
        cin>>x;
        a[i]= a[i-1]+ c[x];
    }

    cin>> m;
    for (int i= 1; i<= m; i++) {
        int x;
        cin>> x;
        b[i]= b[i-1]+ c[x];
    }
    
    vector<int> res;
    if (n> m) {
        res = kaka(b, a, m, n);
    } else {
        res = kaka(a, b, n, m);
    }
    swap(res[1], res[2]);
    cout<< res[0]<<' '<<res[1]<<' '<< res[2]<< endl;

}

'''

# bài 2 đề 7
'''
#include <bits/stdc++.h>
using namespace std;

int n,m,k;
int dp[15][1001][1001];
string s,t;

int main(){
	cin>> n>>m>>k;
	cin>> s>>t;
	
	s=' '+ s;
	t='#'+t;
	
	for ( int p=1; p<= k; p++){
		for ( int i=p; i<= n; i++){
			for ( int j= p;j<= m; j++){
				if ( s[i]== t[j]){
					dp[p][i][j]= max( dp[p][i-1][j], dp[p][i][j-1]);
					for ( int l= 1; l<= min(n,m); l++){
						if ( s[i-l+1] == t[j-l+1] ){
							dp[p][i][j]= max( dp[p][i][j], dp[p-1][i-l][j-l]+l);
						}else{
							break;
						}
					}
				}else{
					dp[p][i][j]= max( dp[p][i-1][j], dp[p][i][j-1]);
				}
			}
		}
	}
	if ( dp[k][n][m]==0){
		cout<<-1;
	}else{
		cout<< dp[k][n][m];
	}
}
'''
# bài 3 đề 7
'''
# include <bits/stdc++.h>
using namespace std;

int n,t;
int a[3* 1000001];
deque<int> ma, mi;
int res=1;



int main(){
	cin>> n>>t;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	int i=1, j=1;
	mi.push_back(1); ma.push_back(1);
	
	while ( i<= j && j<= n){
		if ( a[ma.front() ] - a[ mi.front()] <= t ){
			res= max(res,  j-i+1);
			j++;
			
			while (  !mi.empty() && a[j]<  a[mi.front()] ){
				mi.pop_front();
			}
			while (  !mi.empty() && a[j]<  a[mi.back()] ){
				mi.pop_back();
			}
			mi.push_back(j);
			
			while (  !ma.empty() && a[j]> a[ma.front()]  ){
				ma.pop_front();
			}
			while (  !ma.empty() && a[j]> a[ma.back()]  ){
				ma.pop_back();
			}
			ma.push_back(j);	
		}else{
			i++;
			while ( mi.front()<i){
				mi.pop_front();
			}
			while ( ma.front()<i){
				ma.pop_front();
			}
		}
	}	
	cout<<res<<endl;
}
'''

# bài 1 đề 8

# 6 4
# -2 5 6 10 -5 0
# -10
# 5
# -4
# 11

'''   

# include <bits/stdc++.h>
using namespace std;

int n,q;
int a[1001];
int Q[1001];
int dp[1001];


int main(){
	cin>> n>> q;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	for ( int i= 1; i<=q; i++ ){
		cin>> Q[i];
	}
	
	for ( int i=1; i<= q; i++){
		int ma=0;
		for ( int j= 1; j<= n; j++){
			if ( Q[i]>= a[j] ){
				dp[j]= dp[j-1]+1;
			}else{
				dp[j]=0;
			}
			ma= max( ma, dp[j]);
		}
		cout<< ma<<endl;
	}
	
}

'''


# bài 2 đề 8
'''
#include <bits/stdc++.h>
using namespace std;

int t;
int n;
double dp[1000001][4]; 
double a[1000001];

int main() {
    cin >> t;
    while (t--) {
        memset(a, 0, sizeof(a));
        memset(dp, 0, sizeof(dp));
        
        cin >> n;
        for (int i = 1; i <= n; i++) {
            cin >> a[i];
        }
        
        if (n >= 2) {
            dp[1][2] = a[2];
        }
        
        for (int i = 2; i <= n; i++) {
            if (i < n) {
                dp[i][0] = max(dp[i-1][3], dp[i-1][1]) + (a[i-1] + a[i+1]) / 2;
                dp[i][1] = max(dp[i-1][1], dp[i-1][3]) + a[i-1];
                dp[i][2] = max(dp[i-1][2], dp[i-1][0]) + a[i+1];
                dp[i][3] = max(dp[i-1][0], dp[i-1][2]);
            } else {
                dp[i][1] = max(dp[i-1][1], dp[i-1][3]) + a[i-1];
                dp[i][3] = max(dp[i-1][0], dp[i-1][2]);
            }
        }

       	cout << fixed << setprecision(1);
        cout << max(dp[n][1], dp[n][3]) << endl;
    }
    return 0;
}
'''

# bài 3 đề 8
'''   

# include <bits/stdc++.h>
using namespace std;


int n,k;
long long a[401];

long long dp[401][401];

int main(){
	cin>> n>>k;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= k; j++) {
            dp[i][j] = 1e8; 
        }
    }
    
	dp[1][0]=0;
	for ( int i=2; i<= n; i++){
		long long s=0;
		long long ma= 0;
		for ( int j=i; j>0; j--){
			s+= a[j];
			ma= max( ma, a[j]);
		}
		dp[i][0]= ma*i - s;
	}
	for ( int i=2; i<= n; i++){
		for ( int d=1; d<= k; d++){
			long long s=0; long long ma=0;
			for ( int j=i; j>1; j--){
				s+= a[j];
				ma= max( ma, a[j]);
				dp[i][d]= min( dp[i][d], dp[j-1][d-1] + ma*(i-j+1) - s) ;
			}
		}
	}
	cout<<dp[n][k];
}
'''

# bài 1 đề 9
'''   
# include <bits/stdc++.h>
using namespace std;

int a[3];

int main(){
	for ( int i=1; i<= 3; i++){
		cin>> a[i];
	}
	sort( a, a+3);
	cout<< a[3]*a[2];
}
'''

# bài 2 đề 9
'''
# include <bits/stdc++.h>
using namespace std;

int n;
int a[304];
int ma=-1000;

int main(){
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	for ( int i=1; i<= n; i++){
		ma= max( ma, __gcd( a[i], a[i-1]));
	}
	cout<<ma<<endl;
}
'''  

# bài 3: mật khẩu

'''
# include <bits/stdc++.h>
using namespace std;

int n;
int x,y,z;

int main(){
	cin>> n;
	cin>> x>> y>>z;
	
	
	string sx="";
	string sy="";
	string sz= "";
	
	for ( int i=0; i<x; i++){
		sx.push_back(char(i%2+ 65));  // i%2=1 hoặc i%2=0
	}
	for ( int i=0; i< y; i++){
		sy.push_back(char(i%2+ 97));
	}
	for ( int i=0; i< z; i++){
		sz.push_back(char(i%2+ 48));
	}
	cout<< sz+ sx+sy;
}
Nếu i % 2 == 0, thì giá trị là 97, tương ứng với ký tự 'a'.
Nếu i % 2 == 1, thì giá trị là 98, tương ứng với ký tự 'b'.
Vậy, chuỗi sy sẽ luân phiên giữa 'a' và 'b', và có độ dài y.\


còn lại tương tự
'''

# bài 5:
'''   
# include <bits/stdc++.h>
using namespace std;

int n;
int a[1000001];
int res;
int f[1000001];

int main(){
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	for ( int i=1; i<= n; i++){
		f[i]=0;
		for ( int j=0; j< i; j++){
			if ( a[j]< a[i]){
				f[i]= max( f[i], f[j]+1);
			}
		}
		res= max( res, f[i]);
	}
	cout<<n- f[n];
	
	
}
'''
# tối ưa cho n lớn hơn 10^ 3 : đả đảo quy hoạch động

'''
# include <bits/stdc++.h>
using namespace std;

int n;
int a[1001];
int dp[1001];

int main(){
	cin>> n;
	vector<int> b(n);  // lua các phan tu cua day con tang dan
	int ma=0;
	
	for ( int i=0; i< n; i++){
		cin>> a[i];
		b[i]=1e8;
	}
	
	for ( int i=0; i<n; i++){
		dp[i]= lower_bound( b.begin(), b.end()+ ma+1,a[i] )- b.begin()  ;  // tim trong b gia tri >=a[i]
		ma = max( ma, dp[i]+1);// cap nhat do dai day con tang
		b[dp[i]]= a[i];  // cho a[i] thoai man be hon do vao b[i]	
	}
	
	cout<<n- ma<<endl;
	
}
'''


# bài 1 đề 10
'''
# include <bits/stdc++.h>
using namespace std;

int n;
int dp[1001];
vector<int> a;

bool check( int x){
	for ( int i=2; i*i<= x; i++){
		if ( x%i==0){
			return false;
		}
	}
	return true;
}

int main(){
	for ( int i=2; i<= 1000; i++){
		if ( check(i)){
			a.push_back(i);
		}
	}	
	for ( int i=0; i< a.size(); i++){
		for ( int s=1000;  s>= a[i]; s--){
			for ( int k=1; k<= 2; k++){
				if ( s>= k*a[i]){
					dp[s]= max ( dp[s], dp[ s-k*a[i] ]+k  );
				}
			}
		}
	}

	
	while ( cin>>n){
	
		if ( n==1){
			cout<<1<<endl;
		}else{
			cout<<dp[n]<<endl;
		}
	}
}

'''




# bài 2 đề 10

# cách 1: saiiiiii
'''   
# include <bits/stdc++.h>
using namespace std;

int n,k,b;
int a[1001];
int f[1001];
int main(){
	
	cin>> n>> k>>b;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+a[i];
	}
	
	
	int x= b/n;
	int y= b- (n*x);
	
	int res1=  f[n]*( x+1)  + f[y]  ;
	
	int x1= (b+k)/n;
	int y1= (b+k)  - (n*x1);
	
	int res2=    f[n]*( x1+1)  + f[y1];
	
	cout<< res2- res1<<endl;
	
}

'''

# cách 2:


'''   
# include <bits/stdc++.h>
using namespace std;

int n,k,b;
int a[1001];
int sum=0;
int main(){
	cin>> n>>k>>b;
	
	for ( int i=0; i<n; i++){
		cin>> a[i];
	}
	b= ( b-1)%n;  // tìm vị trí
	for ( int i=0; i<k; i++){
		sum+= a[(b+i)%n];
	}
	cout<< sum;
}



'''

# bài 3 đề 10



# chưa done
'''   
# include <bits/stdc++.h>
using namespace std;

int dp[10003];
int truy_vet[10003];

string s,con;

vector<int> res;
int n;

map<string, int> m;


int main(){
	
	cin>> s;
	
	while ( cin>> con){
		n++;
		m[con]=n;
		
	}
	
	n= s.size();
	
	
	s= ' '+ s;
	
	for ( int i=1; i<= n; i++){
		
		con='';
		for ( j=i; j> max( i-16, 0); j--){
			
			con= s[j]+ 1;
			
			if ( m.find (con)!= m.end()  &&  dp[i]> dp[j-1]+1){
				
				dp[i]= dp[j-1]+1;
				truy_vet[i]= { m[con], i-j+1};
			}
			
			
		}
		
		
	}
	
	if ( dp[n]==n){
		cout<< 0;
	}else{
		
		cout<< dp[n]<< endl;
		
		
		for ( int i=n; i>0; i-truy_vet[i].second){
			
		}
	}
	

}
'''


# bài 4:
'''   
# include <bits/stdc++.h>
using namespace std;

int n,m;

long long t[103];

priority_queue< long long, vector<long long>, greater<long long >  > q;


int main(){
	
	cin>> n>>m;
	
	for ( int i=1; i<= n; i++){
		
		cin>> t[i];
		
	}
	
	sort(  t+1, t+n+1, greater<int> () );
	
	if ( n<= m){
		cout<< t[1];
		return 0;
	}
	
	
	for (  int i=1; i<= m; i++){
		q.push(t[i]);
	}
	
	for ( int i= m+1; i<= n; i++){
		long long x= q.top();
		
		q.pop();
		q.push( x+ t[i]);
	}
	
	
	long long res=0;
	while ( !q.empty()){

		res= max( res, q.top());
		q.pop();
	}
	
	
	cout<<res<<endl;
	
	
}
'''
# bài 5:





# bài 1 đề 11

'''    
# include <bits/stdc++.h>
using namespace std;



int res;
string s;

int main(){
	cin>> s;
	
	for ( auto x: s){
		if ( x =='0' ||  x=='1' ){
			continue;
		}else{
			res+=1;
		}
	}
	cout<<res<<endl;
}

'''   
# bài 2 đề 11

'''

# include <bits/stdc++.h>
using namespace std;

int n,m;
int a[100001], b[1000001];



int main(){
	
	
	cin>>n>>m;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	for ( int i=1; i<= m; i++){
		cin>> b[i];
	}
	
	sort( a+1, a+n+1);
	sort( b+1, b+n+1);
	
	int res;
	
	int i=1, j=1;
	
	while ( i<= n && j<= m){
		if ( a[i]> b[j]){
			i+=1;
			j+=1;
			res++;
		}else{
			j+=1;
		}
		
	}
	
	cout<<res<<endl;
}
'''

# bài 3 đề 11:

'''     
# include <bits/stdc++.h>
using namespace std;


int n;

long long t;

int a[100001], b[100001];

int res;
priority_queue<  int> q;

int main(){
	
	cin>> n>> t;
	
	for ( int i=1; i<= n; i++){
		
		cin>> a[i]>> b[i];
	}
	
	int tong=0;
	
	int ans= -1e9;
	for ( int i=1; i<= n; i++){
		
		tong+= b[i];
		res+=1;
		q.push( b[i]);
		
		while ( !q.empty() && tong + a[i] > t ){
			 
		
			tong-= q.top();
			res-=1;
			q.pop();
			
		}

		ans= max( ans, res);
		
	}
	
	cout<< ans;
	
	
}

'''

# bài 4 đề 11

'''   
# include <bits/stdc++.h>
using namespace std;

int t;
int n,m;
vector <int> adj[10001];
bool visited[10001];
int d[10001];
string ok;

void DFS(int u) {
    if (ok == "YES") {
        return;
    }
    visited[u] = true;
    for (auto v : adj[u]) {
        if (!visited[v]) {
            d[v] = d[u] + 1;
            DFS(v);
        } else if ((d[u] - d[v]) % 2 == 0) {
            ok = "YES";
            return;
        }
    }
}


void kaka(){
	
	for ( int i=1; i<= 10001; i++){
		adj[i].clear();
	}
	memset( visited, false, sizeof( visited));
	memset( d, 0, sizeof( d));
	ok="NO";
	
	
	cin>> n>>m;
	for ( int i=1; i<= m ; i++){
		int x,y;
		cin>> x>>y;
		adj[x].push_back( y);
		adj[y].push_back(x);
	}
	
	
	for ( int i=1; i<= n; i++){
		if ( !visited[i]){
			DFS(i);
			if ( ok== "YES"){
				break;
			}
		}
		
	}
	cout<< ok<<endl;
}


int main(){
	cin>> t;
	for ( int i=1; i<= t; i++){
		
		kaka();
		
	}
}

'''



# bài 1 đề 12

'''    
# include <bits/stdc++.h>
using namespace std;

int n;
int a[10001];
int res;

int main(){
	
	cin>> n;
	for (  int i=1; i<= n; i++){
		cin>> a[i];
	}
	sort( a+1, a+n+1);
	for ( int i=1; i<= n-2; i++){
		for ( int j=i+1; j<=n-1; j++){
			int x= a[i]+ a[j];
			
			int k=  ( lower_bound( a+j+1, a+n+1, x)) - a  ;
			if ( k<=n  &&  a[k]== a[i]+ a[j]  ) {
				res+=2;
			}
		}
	}
	
	cout<< res;
}


# ac sub 3

dùng công thức


duyệt từ 3-> n
ans+= 2*(i-1)/2;

'''


# bài 2 đề 12




''''    
# include <bits/stdc++.h>

using namespace std;

int n,p,l;
double w[1001], v[1001];
double dp[1001];
int res;


int main(){
	cin>> n>> p>> l;
	
	for ( int i=1; i<= n; i++){
		cin>>w[i]>> v[i];
	}
	
	
	

	for ( int i=1; i<= n; i++){
		
		int tong=0;
		double vv=1000000;
		dp[i]= 1000000;
		for ( int j=i ;j>0; j--){
			tong+= w[j];
			vv= min( vv, v[j]);
			if ( tong<= p ){
				dp[i]= min( dp[i], dp[j-1]+ l/vv);
			}
			
			
		}
	}
	
	cout<<setprecision(2)  << fixed<< dp[n]; 
}
'''
# bài 3:
'''   
# include <bits/stdc++.h>
using namespace std;

int n,m,s,t;

vector< pair< int, int>  > adj[10001];

void dj( int s, int t){
	
	vector< int>  dist( n+1, 1e9);
	vector<  int > par( n+1, -1);
	
	priority_queue< pair< int, int>  , vector< pair<int, int> > , greater<  pair<int, int> > > q;
	
	dist[s]= 0;
	
	q.push({0,s});
	
	while ( !q.empty()){
		
		pair<int, int> top= q.top() ;
		
		q.pop();
		
		// first = w; second = s;
		if ( top.first> dist[ top.second]){
			continue;
		}
		
		for ( auto x: adj[ top.second  ]){
			
			int v= x.first;
			int w= x.second;
			
			if ( dist[  top.second]+ w<  dist[v]  ){
				dist[v]= dist[top.second]+ w;
				
				par[v]= top.second;
				
				q.push( { dist[v], v});
			}
			
			
		}
	}
	
	cout<< dist[t];
}


int main(){
	cin>> n>>m>> s>>t;
	for ( int i=1; i<= m; i++){
		int x,y,w;
		cin>>x>>y>>w;
		adj[x].push_back( {y,w} );
		adj[y].push_back( {x,w} );
		
	}
	dj(s,t);
}
'''



# bài 1 đề 13

# bài 2 đề 13
''' 

# include <bits/stdc++.h>
using namespace std;

int n,k;

long long a[401];
long long dp[401][401];

int main(){
	
	cin>> n>>k;
	// k: so lan thay doi
	
	for( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	// dp[i][j] la do lang phi nho nhat tai vi tri i thuc hien j lan thay doi
	for ( int i=0; i<= n; i++){
		for( int j=0; j<= k; j++){
			dp[i][j]= 1e18; 
		}
	}
	
	dp[1][0]=0;  // tai vi tri 1, 0 lan thay doi thi R= a[1]-> R- a[1]=0
	
	for ( int i=2; i<= n; i++){
		long long s=0;
		long long ma=0;
		for ( int j=i; j>0; j--){
			s+= a[j]; // tong doan tu 1->
			ma= max( ma, a[j]);   // khi chua thay doi, thi se lay do cao lon nhat
			// tong nguyen doan tu 1->i, 0 thay doi
			
			
		}
		dp[i][0]= ma*i - s;
		
	}

	// da co dp[1][0] ( tai 1 chi duoc thay doi 1 lan)
	for ( int i=2; i<= n; i++){
		for ( int  d=1; d<= k; d++){
			long long s=0; long long ma=0;
			
			for ( int j=i; j>0; j--){
				
				s+= a[j];
				ma= max( ma, a[j]);
				dp[i][d]= min( dp[i][d], dp[ j-1][d-1]+ ma*(i-j+1)- s  );
				
			}
			 
			
		}
		
		
	}
	cout<< dp[n][k];
	
	
}
'''



# bài 1 đề 14
'''   
# include <bits/stdc++.h>
using namespace std;

int x,y,n;
int res;
int a[8];
int f[9];

int main(){
	cin>> x>>y>>n;
	
	
	for ( int i= 1; i<= 8;i++){
		if (i==1){
			a[i]= y;
		}else if ( i==7 || i==8  ) {
			a[i]= y;
		}else{
			a[i]= x;
		}
		f[i]= f[i-1]+ a[i];
		
	}
	
	if ( n<=8){
		cout<< f[n]<< endl;
	}else{
	
		res+= (n/8)* f[8]  + f[ n%8 +1]- f[1]   ;
		cout<< res;
	}
}
'''

# rút gọn hơn tý


'''   
# include <bits/stdc++.h>
using namespace std;

int x,y,n;

int main(){
	cin>> x>>y>>n;
	int c= n/7;
	int kaka=n%7;
	cout<< c*( 2*y+ 5*x)+  (y+ (kaka-1)*x)  ;
	
}
'''
# bài 2 đề 14

'''   
# include <bits/stdc++.h>
using namespace std;

int n,s;
int a[100001];
int res;

bool check( int mid){
	
	int tong=0;
	for ( int i=1; i<= n; i++){
		if ( a[i]>=mid){
			tong+= a[i]- mid;

		}
	}
	return tong>= s;
}

int main(){
	
	cin>>n>> s;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	int l= 0; int r= *max_element(a+1, a+n+1);
	
	while ( l<= r){
		int mid= ( l+r)/2;
		
		if ( check(mid)){
			res= mid;
			l= mid+1;
		}else{
			r= mid-1;
		}
	}
	cout<< res<<endl;
}
'''

# bài 3 đề 14
'''  
# include <bits/stdc++.h>
using namespace std;


int n;
int keke=1;
int main(){
	cin>> n;
	for ( int i=1; i<= n; i++){
		int x;
		cin>>x ;
		keke*=x;
	}
	
	int res=1;
	
	for ( int i= 2; i*i<= keke; i++){
		int dem=0;
		while ( keke%i==0){
			dem+=1;
			keke/=i;
		}
		if ( dem!=0){
			res*= ( dem+1);
		}
		
	}
	if ( keke>1){
		res*=(1+1);
	}
	
	cout<<res<<endl;
}
'''

# bài 4 đề 14



# bài 1 đề 15

'''   
# include <bits/stdc++.h>
using namespace std;


int a,b;
int res=0;

int main(){
	
	cin>> a>>b;
	for ( int i=1; i*i<= a; i++){
		if ( a%i==0){
			int y= a/i;
			
			if ( b%(3*i)==0){
				res+=i;
				
			}
			if  ( ( b%(3*y)==0) && ( i!=y) ) {
				res+=y;
			}
		}
	}
	cout<< res<<endl;
	
	
	
}
'''

# bài 2 đề 15


'''   

# include <bits/stdc++.h>
using namespace std;

int n;
string s;
int f[100001];

int main(){
	
	cin>> n;
	int res; 
	 
	for ( int i=1; i<= n; i++){
		cin>> s;
		
		s=' '+s;
		
		f[1]=1;
		
		for ( int i=1; i< s.size(); i++ ){
			if ( s[i]== s[i-1]){
				f[i]= f[i-1]+1;
			}else{
				f[i]=1;
				
			}
			res= max(res, f[i]);
		}
	}
	cout<< res<<endl;
}

'''



# bài 3 đề 15
'''      
# include <bits/stdc++.h>
using namespace std;

int n;
vector<pair<int,int> > a;
vector<pair<int,int> > b;

int hehe(vector<pair<int,int> > a){
	int res=1;
	sort( a.begin()  , a.end());
	for ( int i=1; i<  a.size(); i++){
		if ( a[i].second <  a[ i-1 ]. second    ){
			res+=1;
		}
	}
	return res;
}

int main(){
	cin>> n;
	int x; 
	for ( int i =1; i<= n; i++     ){
		cin>> x;
		if ( x%2==1){
			a.push_back({x,i});
		}else{
			b.push_back({x,i});
		}
	} 
	cout<< hehe(a)<<'\n'<<hehe(b)<<endl;
	
	

}
'''

# bài 4 đề 15

# bài 1 đề 16

'''   
# include <bits/stdc++.h>
using namespace std;

int a,b;

vector<int> C(100003, 1);



int main(){
	
	for ( int i=2; i*i<= 100001; i++){
		for ( int j=i*i; j<= 100001; j+=i){
			C[j]+=i;
			if ( i*i!=j){
				C[j]+= j/i;
			}
		}
	}
	
	
	cin>> a>>b;
	int res=0;
	for ( int i=a; i<= b; i++){
		if ( C[i]>i){
			res+=1;
		}
	}
	
	cout<< res<<endl;

}
'''
# bài 2 đề 17

'''    
# include <bits/stdc++.h>
using namespace std;

int n,m;
int a[1001];

int main(){
	cin>> n>>m;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	sort(a+1, a+n+1, greater<int>());
	m-= a[1];
	
	int res=1;
	int i=2;
	while ( m>0 && i<=n){
		m-= a[i];
		m++;
		res+=1;
		i+=1;
	}
	if ( n==1 && a[i]>=m){
		cout<<1;
	}else if ( m>0  ){
		cout<<-1<<endl;
	}else{
		cout<<res<<endl;
	}
}
'''

# bài 3 đề 16
'''  
# include<bits/stdc++.h>
using namespace std;

# define  N 200000

int chan[ N+3], le[N+3];



int n,k;

void sub12(){
	
	int res=0;
	
	for ( int i=1; i<=n; i++){
		for ( int j=i+1; j<= n; j++){
			
			int x= chan[j]- chan[i-1];
			int y= le[j]- le[i-1];
			
			
			if ( 0<x&&  0< y && 0<= x-y && x-y<= k ){
				res+=1;
			}
		}
	}
	cout<<res<<endl;
}

void sub34(){
	int res=0;
	
	map<int,int> m;
	
	queue<int> q;
	
	q.push(0);
	q.push(1);
	
	for ( int i=2; i<= n; i++){
		
	}
	
}


int main(){
	cin>>n>>k;
	int x;
	for ( int i=1; i<= n; i++){
		
		cin>> x;
		
		if ( x%2==0){
			chan[i]= chan[i-1] +x;
			le[i]= le[i-1];
			
		}else{
			le[i]=le[i-1]+x;
			chan[i]= chan[i-1];
		}
	}
	
	if ( n<= 2000){
		sub12();
	}
}
'''


# bài 1 đề 17


'''  
# include <bits/stdc++.h>
using namespace std;

int n;
int a[100001];
int f[100002];
int res;
map<long long, long long> m;
int main(){
	
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+ a[i];
		
		m[f[i]]+=1;
		if ( f[i]==0){
			res+=1;
		}
	}
	int tong;
	for ( int i=1; i<= n; i++){
		if ( m[f[i]]>=2){
			tong+=1;
		}
	}
	
	cout<<res+ tong/2<<endl;
	
	
	
	
	
	
	
	
}


'''

# bài 2 đề 17
'''    
# include<bits/stdc++.h>
using namespace std;


int n;
int a[10001];
int b[10001];
int f[10003][10003];

int main(){
	
	cin>>n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	
	}
	
	for ( int i=1; i<= n; i++){
		b[i]= a[n-i+1];
	}
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= n; j++){
			if ( a[i]== b[i]) {
				f[i][j]= f[i-1][j-1]+1;
			}else{
				f[i][j]= max( f[i-1][j], f[i][j-1]);
			}
		}
	}
	
//	string res=" ";
//	
//	for ( int x=n, y= n; x>0  && y>0 ; ){
//		if ( a[x]== b[y]){
//			res+= string(a[x]);
//			x--;
//			y--;
//		}else{
//			if ( f[x-1][y]> f[x][y-1] ){
//				x--;
//			}else{
//				y--;
//			}
//		}
//	}
//	
//	reverse( res.begin(), res.end());
//	cout<<res<<endl;
	
	cout<< n-f[n][n]<<endl;
}
'''

# bài 3 đề 17
'''  
#include<bits/stdc++.h>
using namespace std;


int n, m;


int khop;

vector<int> adj[1001];
bool visited[1001];


void BFS(int u){
    visited[u] = true;

    queue<int> q; q.push(u);

    while(!q.empty()){
        int u = q.front();
        q.pop();
        for(int v : adj[u]){
            if(!visited[v]){
                q.push(v);
                visited[v] = true;
            }
        }
    }

}


int main(){

    cin >> n >> m;

    for(int i = 1; i <= m; i++){
        int x, y; cin >> x >> y;
        adj[x].push_back(y);
        adj[y].push_back(x);
   }

   for(int i = 1; i <= n; i++){
        int cnt = 0;
        memset(visited, false, sizeof(visited));
        visited[i] = true;
        for(int j = 1; j <= n; j++){
            if(!visited[j]){
                cnt++;
                BFS(j);
            }
        }

        cout<<cnt<<endl;
   }




}

'''

# bài 1 đề 18

# res= max( abs( x1-x2), abs( y1-y2))


# bài 2 đề 18


'''  
# include <bits/stdc++.h>
using namespace std;

int n;
int a[100001];



int main(){
	cin>>n;
	
	int res=0;
	int tong=0;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		if ( a[i] != 0 && a[i]%3==0){
			res+=1;
			tong+= (a[i]);
		}
	}
	
	cout<< res<<endl;
	cout<< ( tong - res* res)/3<<endl;
	
	
	
}
'''

# bài 3 đề 18

'''
# include <bits/stdc++.h>
using namespace std;


string n;
int a[11];

int main(){
	
	cin>> n;
	
	
	int tong=0;
	for ( auto x: n){
		a[ x-'0']+=1;
		tong += x-'0';
	}
	
	
	if ( a[0]==0 ||  tong %3!=0){
		cout<< -1<< endl;
	}else{
		for ( int i= 9; i>=0; i--){
			for ( int j=1; j<= a[i]; j++){
				cout<< i;
			}
		}
	}
	
}
'''

# bài 4 đề 18
'''
# include <bits/stdc++.h>
using namespace std;

int n;


int main(){
	
	cin >>n;
	for ( int i=1; i<= n; i++){
		int b,k;
		int a[100001];
		cin>> b>>k;
		int tong=0;
		int ma=-10000;
		for ( int i= 1; i<= b; i++){
			cin>> a[i];
			tong+= a[i];
			ma= max( ma, a[i]);
		}
		
		
		if ( tong %k!=0){
			cout<< "NO"<<endl;
		}else{
			if ( ma > ( tong /k)){
				cout<< " NO"<<endl;
			}else{
				cout<< "YES"<<endl;
			}
		}
		
		
	}
}
'''

# bài 1 đề 19

'''     

# include <bits/stdc++.h>
using namespace std;


int n;
int a[1000001];
int minL[1000001], maxL[1000001], minR[1000001], maxR[1000001];


int main(){
	
	
	cin>> n;
	
	for ( int i=1; i<= n;i++){
		cin>> a[i];
	}
	
	minL[1]=maxL[1]= a[1];
	for ( int i= 2 ; i<= n; i++){
		minL[i]= min( minL[i-1], a[i]);
		maxL[i]= max( maxL[i-1], a[i]); 
	}

	minR[n]= maxR[n]= a[n];
	for ( int i= n -1; i> 0; i--){
		minR[i]= min( minR[i+1], a[i]);
		maxR[i]= max( maxR[i+1], a[i]); 
	}
	
	
	int res=-1e8;
	for ( int i=2; i<  n; i++){
		res= max(  res, 2*a[i] + abs( minL[i-1]- minR[i+1]));
		res= max(  res, 2*a[i] + abs( minL[i-1]- maxR[i+1]));
		res= max(  res, 2*a[i] + abs( maxL[i-1]- minR[i+1]));
		res= max(  res, 2*a[i] + abs( maxL[i-1]- maxR[i+1]));
	}
	
	
	cout<< res<<endl;
}
'''
# bài 2 đề 19
'''   
# include <bits/stdc++.h>
using namespace std;


int n,k;
int a[1000001];
int minR[1000001], maxR[1000001];


int main(){
	
	
	cin>> n>>k;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	long long tong=0;
	
	for ( int i= n-k+1; i<= n;  i++){
		tong += a[i];
		minR[ n-k+1]= maxR[n-k+1]= tong;
		
	}
	
	
	tong =0;
	for ( int i=1; i<k; i++){
		tong+= a[i];
	}
	
	for (int i=k; i<=  n-k; i++){
		tong+= a[i]- a[i-k];
		
	}
	
}
'''


# bài 3 đề 19
'''  
# include <bits/stdc++.h>
using namespace std;


// de bai
int n,m,k;
int a,b;
vector< int> d1;
vector< int> d2;
int c[5001];
vector< pair< int, int> > adj[5001];
// bo sung


vector<int> dj( int s){
	
	vector< int> dist( n+1, 1e9);
	priority_queue<pair< int, int> , vector<pair< int, int> > , greater< pair<int, int> > > q;
	
	dist[s]=0;
	q.push( {0,s});
	
	while (!q.empty()){
		pair< int, int > top= q.top();
		
		q.pop();
		
		if ( top.first > dist[ top.second]){
			continue;
		}
		
		for ( auto x: adj[ top.second]){
			if ( dist[ top.second ] + x.second < dist[ x.first]){
				dist[x.first]= dist[top.second]+ x.second;
				q.push( { dist[x.first], x.first});
			}
		}
	}
	
	return dist;
	
	
}



int main(){
	cin>>n>>m>>k;
	
	cin>> a>>b;
	for ( int i=1; i<= k; i++){
		int p,h;
		cin>> p>> h;
		
		c[p]= h;
	}
	
	for ( int i=1; i<= m; i++){
		int x,y,w;
		cin>> x>>y>> w;
		adj[x].push_back({y,w});
		adj[y].push_back({x,w});
	}
	
	
	d1= dj(a);
	d2= dj(b);
	
	int res=10000;
	for ( int i=1; i<= n; i++){
		if ( c[i]>0){
			res= min( res, d1[i]+ d2[i]+ c[i]);

		}
	}
	
	cout<<res<<endl;
	
}
'''






# bài 1 đề 20

'''     
# include <bits/stdc++.h>
using namespace std;


int n;
int a,b, c,d;

int prime[1000001];

void bns() {
    fill(prime, prime + 1000001, 1);  
    prime[1] = 0;  
    for (int j = 2; j * j <= 1000001; j++) {
        if (prime[j] == 1) {
            for (int i = j * j; i <= 1000001; i += j) {
                prime[i] = 0;  
            }
        }
    }
}
int main(){
	
	
	cin>> n;
	cin>> a >> b >>c >>d;
	
	bns();
	
	for ( int i=a; i<= b; i++){
		bool ok=true;
		for ( int j= c; j<= d; j++){
			if ( prime[i+j]==1){
				ok = false;
				break;
			
			}
			
		}
		if ( ok){
			cout<< "Tam"<<endl;
			return 0;
		}
		
	}
	cout<< "Cam"<<endl;
	return 0;
	
	
	
	
	
}
'''
# bài 2 đề 20

'''
# include <bits/stdc++.h>
using namespace std;

string s;
string X[]={"RWY","RYW","WYR","WRY", "YWR", "YRW"};

int main(){	
	
	cin>> s;
	int res=-1000;
	for ( int i=0; i< 6; i++){
		string x= X[i];
		int d=0;
		for ( int j=0; j< s.size(); j++){
			if ( s[j]== x[ d%3]){
				d+=1;
			}
		}
		res= max( res, d);
	}
	cout<<res<<endl;
	
	
}
'''


# bài 3 đề 20




