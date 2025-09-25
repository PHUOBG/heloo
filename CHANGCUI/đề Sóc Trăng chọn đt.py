# bài 1:
''' 

# include <bits/stdc++.h>
using namespace std;

int n,m;

vector<pair<int,int>> adj[1001];

void dj(int s, int t){
	vector<int> dist( n+1, 1e9);  // luu khoang cach tu dinh nguon den cac dinh khac
	vector<int> par(n+1, -1);
	priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> q;
	
	dist[s]=0;
	
	q.push({0, s});	
	
	while ( !q.empty()){
		
		pair<int,int>top= q.top();
		q.pop();
		
		// first = w, second = s
		if (top.first> dist[top.second]){
			continue;
		}
		
		for ( auto x: adj[top.second]){
			int v= x.first;
			int w= x.second;
			
			// tai vi tri x hien tai, so sanh neu + them dist cua top va dist hien tai cua no
			if ( dist[top.second]+ w < dist[v]){
				dist[v]= dist[top.second]+w;
				
				par[v]= top.second;  // cap nhat cha cua v là top.second
				
				q.push({dist[v], v});
				
				
			}
		}
		
	}
	
	
	// in ra khoang cach tu s -> t
	
	if ( dist[t] == 1e9){
		cout<< " khong co dg di tu s-> t"<<endl;
	}else{
		int kaka= dist[t];
		
		for ( int i=2; i<= sqrt(kaka); i++){
			while ( kaka%i==0){
				kaka/=i;
				cout<< i<<' ';
			}
		}	
		if (kaka>1){
			cout<< kaka<<endl;
		}
	}
//	
//	// truy vet duong di
//	vector<int> truy;
//	// truy lan theo par tu t lui
//	for ( int i=t; i!=-1; i= par[i]){
//		truy.push_back(i);
//	}
//	
//	reverse( truy.begin(), truy.end());
//	for ( auto x: truy){
//		cout<<x<<" ";
//	}
	
	
}

int main(){
	
	cin>> n>>m;
	
	for ( int i=1; i<= m; i++){
		int x, y,w;
		cin>> x>>y>>w;
		adj[x].push_back({y,w});
		adj[y].push_back({x,w});
	}
	
	int s,t;
	cin>> s>>t;
	dj(s,t);
	
}
'''


# bài 2:

'''  
# include <bits/stdc++.h>

using namespace std;

bool check[6][11];

int dx[4]= {-1,0,0,1};
int dy[4]= {0,1,-1,0};

int cnt=0;
//int a[1001][1001];

char a[6][11] = {
    {
        
    },
    {
      ' ', '5', '6', '9', '9', '3', '0', '0', '8', '4', '0'  
    }, 
    {
        ' ', '1','7','4','4','6','9','3','9','2','6'
    },
    {
        ' ', '0', '0', '0', '7', '3', '8', '7', '9', '2', '8'
    },
    {
        ' ', '0', '0', '0', '4', '2', '8', '4','3','0', '0'
    },
    {
        ' ','9', '9', '5', '0', '8', '1', '0', '0', '7', '6'
    }
};


void DFS(  int i, int j){
	check[i][j]= true;
	
	for ( int k=0; k< 4; k++){
		int i1= i+ dx[k];
		int j1= j+ dy[k];
		
		if (i1<=5  && j1<= 10 && i1>= 1 && j1>=1 && a[i1][j1]=='0' && check[i1][j1]== false  ){
			
			DFS(i1, j1);
		}
	}
}

int main(){
	
	for ( int i=1; i<= 5; i++){
		for ( int j=1;j<= 10; j++){
			//cin>> a[i][j];
			if (a[i][j]=='0' && check[i][j]== false){
				cnt+=1;
				DFS(i,j);
			}
		}
	}
	
	cout<<cnt<<endl;
}
'''