#bài 1:
'''   
# include <bits/stdc++.h>
using namespace std;

int n;
int a[21], b[21];
int ma1=-1, mi1=10000;
int ma2=-1, mi2=10000;

int main(){
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i]>> b[i];
		ma1= max( ma1, a[i]);
		mi1= min( mi1, a[i]);
		
		ma2= max( ma2, b[i]);
		mi2= max( mi2, b[i]);
	}
	
	int r1= ma1-mi1;
	
	int r2= ma2-mi2;
	
	int res=  max( r1, r2);
	cout<< res*res<<endl;
}

'''   
# bài 2

# TLE
'''   
# include <bits/stdc++.h>
using namespace std;

int a,b;
int res;
vector<int> f[1000001];
map<vector<int> ,int> ma;

int main(){
	cin>> a>>b;
	
	memset(f, 0, sizeof(f));
	for ( int i=2; i<= 1000001; i++){
		if ( f[i].empty()){
			for ( int j=1; i*j<= 1000001; j++){
				f[i*j].push_back(i);
			}
		}
	}
	
	
	
	for ( int i =a; i<= b; i++){
		if ( ma[f[i]]==0){
			ma[f[i]]  = 1  ;
		}else{
			res+= ma[f[i]];
		}
	}
	cout<<res<<endl;
}
'''
# code chuẩn
''''  
# include <bits/stdc++.h>
using namespace std;

#define long long

const int N=1e6+5;

int d[N];

int X[N];

int cnt[N];

int p,q;
int res;
void sang(){
	
	for ( int i=2; i<= sqrt(N); i++){
		if ( d[i]==0){
			for ( int j=i; i*j<= N; j++){
				d[i*j]=i;
			}
		}
	}
	
	for ( int i=2; i<= N; i++){
		if ( d[i]==0){
			d[i]=i;
		}
	}
	
	
	for ( int i=2; i<= N; i++){
		X[i]=1;
		
		int tmp=i; int cur=0;
		
			while ( d[tmp]!=0){
				if ( d[tmp]!= cur){
					X[i]*= d[tmp];
					cur= d[tmp];
				}
					tmp/= cur;
			}
	}
}

int main(){
	sang();
	cin>> p>> q;
	
	for ( int i=p; i<= q; i++){
		cnt [X[i]]+=1;
	}
	
	for ( int i=p; i<=q; i++ ){
		res+= cnt [X[i]]* ( cnt[X[i]]-1  )/ 2;
	}
	cout<<res;
}
'''







# bài 3:
''' # include <bits/stdc++.h>
using namespace std;

# define int long long

int n,k;
int a[1001][1001];
int t[1001][1001],s[1001][1001];


int res=-1e17;

signed main(){
	
	cin>> n>>k;
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= n; j++){
			cin>> a[i][j];
		}
	}
	
	// o truoc i,j
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= n; j++){
			t[i-j][i]= t[i-j][i-1]+ a[i][j];
			
			// prefixsum [i]= [i-1]+ a[j]
			// i-j: kieu o truoc thi i phai tru di
			
			
			s[i+j][i]= s[i+j][i-1]+ a[i][j];
			
		}
	}
	
	
	// o sau i,j
	
	for ( int i= k/2+1; i<= n-k/2; i++){
		for ( int j= k/2+1; j<= n-k/2; j++){
			
			int m=  t[i-j][i+k/2]- t[ i-j][ i- k/2-1];  
			
			int n= s[i+j][i+k/2]- s[ i+j][ i- k/2-1]; 
			
			
			
			// tru di o i,j
			
			res= max(res, m+n-a[i][j]);
		}
	}
	cout<< res<<endl;
}

'''

# bài 4:
'''    
// hướng giải quyết:
    
    
//        tại giá  trị j, tìm i cách j một đoạn d, tìm k cách j một đoạn d

//  Các phần tử trong multiset được tự động sắp xếp theo thứ tự tăng dần.

# include <bits/stdc++.h>
using namespace std;

int n,d;
int a[100001];
int r[100001], l[100001];
int res;


int main(){
	cin>> n>>d;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	multiset<int> m;
	
	for ( int i=n; i>=1; i--){
		auto it= m.upper_bound(a[i]-d);  // tim phan tu dau tiên trong m lon hon a[i] - d
		// i to ray to tim kiem nhi phan gia tri
		
		
		r[i]= distance( m.begin(), it);  // vi du tu i-> j có bao nhieu phan tu
		
		
		m.insert(a[i]);  // m tuong trung cho a
		
	}
	
	multiset<int> q;
	
	for ( int i=1; i<=n; i++){
		auto it= q.lower_bound(a[i]+d);
		
		if ( it!= q.end()){
			l[i]= q.size() - distance( q.begin(), it);
		}
		
		q.insert(a[i]);
	}
	
	
	for ( int i=2; i<n; i++){
		res+= l[i]* r[i];
	}
	
	cout<<res<<endl;
		
	
	
	
}

'''
# bài 5

'''   
# include <bits/stdc++.h>
using namespace std;

int n,m;
vector<int> adj[50001];
bool visited[20001];

void BFS(int u){
	visited[u]= true;
	
	queue<int> q;
	
	q.push(u);
	
	while ( !q.empty()){
		
		int u= q.front();
		
		q.pop();
		
		for ( int v: adj[u]){
			if (!visited[v]){
				q.push(v);
				visited[v]= true;
			}
		}
	}
}


int main(){
	
	cin>> n>>m;
	for ( int i=1; i<= m; i++){
		
		int x,y;
		cin>> x>>y;
		adj[x].push_back( y);
		adj[y].push_back( x);
	}
	
	
	
	for ( int i=1; i<= n; i++){
		int cnt=0;
		
		memset( visited, false, sizeof(visited)  );
		
		visited[i]= true; // cho i= true-> loai i
		
		// kiem tra nhu binh thuong
		
		for ( int i=1; i<= n; i++){
			if ( !visited[i]){
				BFS(i);
				cnt+=1;
			}
		}
		
		
		cout<< cnt<<endl;
	}
	
	
}
'''
# cách bớt bị TLE


# đồ thị đã được liên thông "có 𝑚 con đường nối các thành phố với nhau"


''''   
# include<bits/stdc++.h>
using namespace std;

int n,m;

vector<int> adj[20001];

bool visited[20001];
bool khop[20001];

int t;
int disc[20001], low[20001];

void DFS( int u, int par){
	
	visited[u]= true;
	t+=1;
	disc[u]= low[u]=t;
	int child=0;
	
	for ( int v: adj[u]){
		
		if ( v==par){
			continue;
		}
		
		if ( !visited[v]){
			DFS( v,u);
			
			child+=1;
			
			low[u]= min ( low[u], low[v]);
			
			if ( par!=-1 && disc[u]<= low[v]){
				khop[u]= true;
			}
		}else{
			low[u]= min(low[u], disc[v]);
		}
	}
	
	if ( par==-1 && child >1 ){
		khop[u]= true;
	}
}


int main(){
	cin>> n>>m;
	
	for ( int i=1; i<= m; i++){
		int x,y;
		cin>> x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	for ( int i=1; i<= n; i++){
		if (!visited[i]){
			DFS(i,-1);
		}
	}
	
	for ( int i=1; i<= n; i++){
		if ( khop[i]){
			cout<<  adj[i].size()<<endl;
		}else{
			cout<< 1<<endl;
		}
	}
	
	
}

'''



