# bài 3 đề 17-18

'''# include <bits/stdc++.h>
using namespace std;

int c,k,n;
int w[103], v[103];

int dp[103][1001];

int main(){
	
	cin>> c>>k>>n;
	
	for ( int i=1; i<= n; i++){
		cin>> w[i]>> v[i];
	}
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<=c; j++){
			if (j>= w[i]){
				dp[i][j]= max( dp[i-1][j], dp[i-1][j- w[i]]  + v[i]      );
			}else{
				dp[i][j]= dp[i-1][j];
			}
		}
	}
	
	cout<< dp[n][c]*k -c<<endl;
	
}

'''
# 18-19

# tặng kẹo
'''#include <bits/stdc++.h>
using namespace std;

int n;
int a[201];
int dp[201][20001];

int main() {
    cin >> n;
    
    int s = 0;
    for (int i = 1; i <= n; i++) {  
        cin >> a[i];
        s += a[i];
    }
    
    int m = s / 2;

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (j >= a[i]) {
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - a[i]] + a[i]);
            } else {
                dp[i][j] = dp[i - 1][j];
            }
        }
    }
    
    cout << s - 2 * dp[n][m] << endl;

    int x = n, y = m;
    vector<int> res;
    vector<int> res2;
    while (x > 0 && y > 0) {
        if (dp[x][y] == dp[x - 1][y]) {
        	res2.push_back(a[x]);
            x -= 1;
        } else {
            res.push_back(a[x]);
            y -= a[x];
            x -= 1;
        }
    }

    for (int i : res) {
        cout << i << " ";
    }
    cout<< endl;
    
    for (int i : res2) {
        cout << i << " ";
    }
    
    
    cout << endl;
}

'''

# 19-20


# bài 1:


'''# include <bits/stdc++.h>
using namespace std;


int n,s;

int w[51], v[51];
int dp[51][101];

int main(){
	
	
	cin>> n>>s;
	
	for ( int i=1; i<= n; i++){
		cin>> w[i]>> v[i];
	}
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= s; j++){
			
			if ( j>=w[i]){
				dp[i][j]= max( dp[i-1][j],  dp[i-1][ j- w[i] ]+   v[i]);
			}else{
				dp[i][j]= dp[i-1][j];
			}
		}
	}
	
	cout<<dp[n][s]<<endl;
	
	
	int x= n;
	int y= s;
	vector<int> res;
	
	int ahihi=0;
	while ( x>0 && y>0){
		
		if ( dp[x][y]== dp[x-1][y]){
			x-=1;
		}else{
			res.push_back(x);
			ahihi+= w[x];
			
			y-= w[x];
			x-=1;
		}
	}
	
	
	for ( int x: res){
		cout<< x<<" ";
	}
	
	cout<< endl;
	cout<< ahihi<<endl;
	
	
}
'''


# bài  3:
'''# include <bits/stdc++.h>
using namespace std;



int n,m;

vector< int> adj[100001];
bool visited[100001];

void DFS( int u){
	visited[u]= true;
	
	for ( int v: adj[u]){
		if ( !visited[v]){
			DFS(v);
		}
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
	int tplt=0;
	for ( int i=1; i<= n; i++){
		if (!visited[i]){
			DFS(i);
			tplt+=1;
		}
	}
	
	
	cout<< tplt<<endl;
	
}
'''
'''# include <bits/stdc++.h>
using namespace std;


int n;
int a[1000001];

bool check( int i, int k){
	for ( int j=0; j< k; j++){
		if ( a[j]== i){
			return false;
		}
	}
	
	return true;
}

int dem=0;
void hoanvi( int k){
	if ( k==n){
		dem+=1;
		for ( int i=0; i< n ; i++){
			cout<< a[i]<<" ";
		}
		
		cout<< endl;
	}else{
		for ( int i=1; i<= n; i++){
			if ( check( i,k)){
				a[k]=i;
				hoanvi( k+1);
			}
		}
	}
}


int main(){
	
	
	
	cin>> n;
	
	hoanvi(0);
	
	cout<< dem<<endl;
}
'''

'''# include <bits/stdc++.h>
using namespace std;



int n;
string a[2]= {"b", "w"};

string temp[10001];

int dem=0;
void sinh( int k){
	
	if ( k==n){
		dem+=1;
		for ( auto x: temp){
			cout<< x<<"";
		}
		
		cout<< endl;
	}else{
		for ( int i=0; i< 2;i++ ){
			temp[k]= a[i];
			sinh( k+1);
		}
	}
}

int main(){
	
	cin>> n;
	sinh(0);
	cout<< dem<<endl;
	
}'''
'''# include <bits/stdc++.h>
using namespace std;

int n,k;
vector< vector< int> > res;
vector< int> b;


void tohop( int l, int k){
	if ( k==0){
		res.push_back( b);
		return ;
	}else{
		for ( int i= l; i< n; i++){
			b.push_back( i+1);
			tohop( i+1, k-1);
			b.pop_back();
		}
	}
}


int main(){
	cin>> n>>k;
	
	tohop(0,k);
	for ( const auto&  x: res){
		cout<< "{";
		for ( auto i: x){
			cout<< i<<",";
		}
		cout<<"}"<<endl;
	}
	
	
	
}
'''


'''# include <bits/stdc++.h>
using namespace std;

int main(){
	int n;
	cin>> n;
	
	int f[10001];
	
	f[0]=1;
	f[1]=1;
	
	for ( int i=2; i< n; i++){
		f[i]= f[i-1] + f[i-2];
	}
	
	for ( int i=0; i< n; i++){
		cout<< f[i]<<" ";
	}
	
}'''


