# bài 1:


# bài 2:
'''   
# include <bits/stdc++.h>
using namespace std;

int n,s;

int a[203];
vector<int> dp(40003,-1);


int main(){
	cin>> n>>s;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	dp[0]=0;
	for ( int i=1; i<=n; i++){
		for ( int j=s; j>=a[i] ; j--){
			if ( dp[j-a[i]] !=-1){
				dp[j]= i;
			}
		}
	}
	
	if ( dp[s]==-1){
		cout<<-1;
	}else{
		vector<int> res;
		int tong=s;
		while ( tong>0){
			res.push_back( a[ dp[tong ]]);
			
			tong-= a[dp[tong]];
			
		}
		
		cout<< 1<<endl;
		for ( auto x: res){
			cout<< x<<' ';
		}
	}
}
'''

# bài 3:
'''   
# include <bits/stdc++.h>
using namespace std;

vector< int> adj[100001];
bool visited[100001];

int n,m;
int cnt;
int dem=0;
vector< int> hehe;

int DFS(int u) {
	
	visited[u]= true;
	dem+=1;
	for ( auto v: adj[u]){
		
		if ( !visited[v]){
			DFS(v);
		}
	}
}


int main(){
	cin>> n>>m;
	for ( int i=1; i<=m; i++){
		int x,y;
		cin>> x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	int ee =0;
	if ( !visited[1]){
		DFS(1);
		ee= dem;
		cnt++;
	}
	
	for ( int i=2; i<= n; i++){

		if ( !visited[i]){
			dem=0;
			DFS(i) ;
			hehe.push_back(dem);
			cnt++;
		}
	}

	sort(hehe.begin(), hehe.end());
	
	if ( cnt==1){
		cout<< n;
	}else{
		cout<< ee+ hehe[0]<<endl;
	}
}
'''
