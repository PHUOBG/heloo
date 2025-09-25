# bài 1:


'''    # include <bits/stdc++.h>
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

# BÀI 3;

'''


#  include <bits/stdc++.h>
using namespace std;


int n,m;

vector< int> adj[20001];
bool visited[200001];


void DFS( int u){
	visited[u]= true;
	for (int v:adj[u]){
		if (!visited[v]){
			DFS(v);
		}
	}
}


int main(){
	
	
	cin>> n>>m;
	
	for (int i=1; i <= m; i++){
		
		int x,y;
		cin>> x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	for (int i=1; i<= n; i++){
		memset(visited, false, sizeof(visited)  );
		visited[i]= true;
		int dem=0;
		for ( int j=1; j<= n; j++){
			if (!visited[j]){
				DFS(j);
				dem+=1;
			}
		}
		
		cout<< dem<<endl;
	}
	
	
	
	
	
	
}'''
