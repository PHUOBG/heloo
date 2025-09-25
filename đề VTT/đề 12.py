#  code lại 
'''

//a+c=-b;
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
