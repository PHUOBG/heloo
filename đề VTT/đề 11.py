# bài 1:

'''# include <bits/stdc++.h>
using namespace std;

string s;

int main(){
	
	
	cin>> s;
	
	int dem=0;
	for ( char i: s){
		
	
		if ( i!= '1' && i!='0'){
			dem+=1;
		}
	}
	
	cout<< dem<<endl;
}
'''
# bài 2:


'''  # include <bits/stdc++.h>
using namespace std;



int n,m;

int a[10001], b[10001];

int main(){
	
	cin>> n>>m;
	
	for ( int i=1;  i<= n; i++){
		cin>> a[i];
	}
	for ( int i=1;  i<= m; i++){
		cin>> b[i];
	}
	
	sort( a+1, a+n+1);
	sort(b+1, b+m+1);
	
	
	int i=n;
	int j=m;
	
	int dem=0;
	while ( i>0 && j>0){
		if ( a[i]>b[j]){
			dem+=1;
			i-=1;
			j-=1;
		}else if (a[i]<=b[j]  ){
			j-=1;
		}
	}
	
	cout<< dem;
	
	
	
}
'''


# bài 4:

'''#  include <bits/stdc++.h>
using namespace std;

int T;
vector<int> adj[10001];
bool color[4];


bool DFS(int u){
	color[u]= 1;	
	for ( int v: adj[u]){
		if ( color[v]==0){
			if ( DFS(v)){
				return true;
			}
		}
		else if ( color[v]==1){
			return true;
		}
	}
	
	color[u]=2;
	return false;
}


int hehe(){
	int n,m;
		
		
	cin>> n>>m;
		
	for ( int i=1; i<= m; i++  ){
		int x,y;
		cin>> x>>y;
			
		adj[x].push_back(y);
		
	}
		
	memset(color, 0, sizeof(color )   );
		
		
	for ( int i=1; i<= n; i++){
			
		if ( color[i]==0){
			if  (  DFS(i)  ){
				cout<< "YES"<<endl;
				return 0;
			} 
		}
	}
	cout<<"NO"<<endl;
	return 0;
}

int main(){
	cin>> T;
	
	for ( int i=1; i<=T; i++){
		hehe();
	}
}'''