# lý thuyết

# queue <int> q_data
# q_data.push(1);


#  https://thptchuyen.ntucoder.net/Problem/Details/5738



'''
# include <bits/stdc++.h>
using namespace std;

int m,n;
int a[21][21];
int dis[21][21];
bool visited[21][21];
int s,t,ii,jj;


int dx[4] = {-1, 1, 0, 0};
int dy[4] = {0, 0, -1, 1};

void DFS( int i, int j){
	
	visited[i][j]= true;
	
	for ( int k=0; k<4; k++){
		
		int i1= i+ dx[k];
		int j1= j+ dy[k];
		
		if ( i1<= m && j1<= n && i1>=1 && j1>= 1 && a[i1][j1]== 1   &&    !visited[i1][j1] ){
			
			if ( i1==s && j1==t ){
				dis[i1][j1]= dis[i][j]+1;
				return;
			}else{
				dis[i1][j1]= dis[i][j]+1;
				
				DFS( i1,j1);
			}
		}
	}
}


int main(){
	
	cin>>m>>n;
	
	for ( int i=1; i<= m; i++){
		for ( int j=1; j<= n; j++){
			char x;
			cin>> x;
			if ( x=='.'){
				a[i][j]= 1;
			}else if (x=='#'){
				a[i][j]= 0;
			}else if ( x=='C'){
				ii=i;
				jj=j;
				a[i][j]=1;
			}else if ( x=='*'){
				s= i;
				t=j;
				a[i][j]=1;
			}
		}
		
		
	}
	
	
	memset(dis,-1,sizeof(dis));
	
	dis[ii][jj]=0;
	
	DFS(ii,jj);
	if ( dis[s][t]==-1){
		cout<<-1<<endl;
	}else{
		cout<< dis[s][t]<<endl;
	}
	
	return 0;
	
	
	
	
}
'''

#https://thptchuyen.ntucoder.net/Problem/Details/8252

'''

# include <bits/stdc++.h>
using namespace std;


int n;

int a[1000001];

int main(){
	
	stack<int> st;
	
	cin>>n;
	
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	for ( int i=1; i<= n; i++){
		if ( !st.empty()){
			if ( st.top() %2== a[i]%2 ){   // cung chan hoac cung le:))))
				st.pop();
			}else{
				st.push(a[i]);
			}
		}else{
			st.push(a[i]);
		}
	}
	
	cout<<st.size()<<endl;
}

'''

# https://thptchuyen.ntucoder.net/ckfinder/userfiles/files/PAIREQUA.pdf
'''     
# include <bits/stdc++.h>

using namespace std;

int n;

int a[10001];

int main(){
	
	deque<int> d;
	
	cin>> n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	for ( int i=1; i<= n; i++){
		
		d.push_front( a[i]);
		
		while (d.size()>1){
			
			// lay top1, top2
			int top1= d.front();
			
			d.pop_front();
			
			int top2= d.front();
			
			
			if (top1==top2){
				
				d.pop_front(); // xoa top2
				d.push_front( top2+1);
			}else{
				// ko can push top2 vi chua xoa
				d.push_front(top1);
				break;
			}
			
		}
	}
	
	
	cout<< d.size()<<endl;
	
	while ( !d.empty()){
		cout<< d.front()<<endl;
		d.pop_front();
	}
}

'''



