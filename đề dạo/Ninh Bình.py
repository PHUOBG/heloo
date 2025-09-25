# bài 2:

# 10
# 1 2 3 6 4 5 9 6 7 8
# 1 2 3 12 6 5 8 2 3 2

'''# include <bits/stdc++.h>
using namespace std;


int n;

int v[10001], a[10001];
int dp[10001];

int main(){
	cin>> n;
	
	for ( int i=1; i<= n; i++){
		cin>> v[i];
	}
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	int res= -1e8;
	
	for ( int i=1; i<= n; i++){
		dp[i]= a[i];
		
		for ( int j=1; j<= i; j++){
			if ( v[i]>v[j]){
				dp[i]= max( dp[i], dp[j]+  a[i]);
			}
		
		}
		res= max( res, dp[i]);
	}
	
	cout<< res<<endl;
	
	
	
}'''



# 23-24

# bai 1;
'''# include <bits/stdc++.h>
using namespace std;


int n,k;
int a[1001];


int main(){
	cin>> n>>k;
	
	int dem=0;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		

	}
	sort( a+1, a+n+1);
	for ( int i=1; i<= n; i++){
		if ( binary_search( a+1, a+n+1, a[i]+ k)){
			dem+=1;
		}
	}
	
	cout<< dem<<endl;
	
	
	
}'''


# vauf 2:


'''# include <bits/stdc++.h>
using namespace std;


int T;

int main(){
	cin>> T;
	
	vector<int> prime( 100001, 1);
	
	prime[1]= 0;
	for ( int i=2; i*i<= 100001; i++){
		if ( prime[i]==1){
			for ( int j= i*i; j<= 100001; j+=i ){
				prime[j]= 0;
			}
		} 
	}
	
	
	int n,k;
	
	int f[100001];
	for ( int i=1; i<=100001; i++){
		f[i]= f[i-1]+ prime[i];
	}
	
	
	for ( int i=1; i<= T; i++ ){
		int n,k;
		cin>> n>>k;
		int dem=0;
		for (int i=2; i<= n; i++){
			
			for ( int j= i; j<= n; j++){
				if (f[j]- f[i-1]  >=k){
					dem+=1;
				}
			}
			
		}
		cout<< dem<<endl;
		
	}
	
}'''

# baif 3:




# 21-22
'''# include <bits/stdc++.h>
using namespace std;


int n;

int a,b;




int main(){
	
	cin>>n>> a>>b;

	vector< set<int>  > prime(1000001);
 	for (int i = 2; i <= 1000000; i++) {
        if (prime[i].empty()) {
            for (int j = i; j <= 1000000; j += i) {
                prime[j].insert(i);
            }
        }
    }
	
	int res=0;
	map<set< int>,int>  m;
	
	for ( int i=a; i<= b; i++){
		
		m[prime[i]]+=1;
		
		res= max(res,m[prime[i]] );
	}
	cout<< res<<endl;
	
}'''

# bai 2:


'''#include <bits/stdc++.h>
using namespace std;

#define int long long

int tree[4 * 100001];
int a[100001];
int n, q;

void build(int id, int l, int r) {
    if (l == r) {
        tree[id] = a[l];  
        return;
    }

    int mid = (l + r) / 2;

    build(id * 2, l, mid);         
    build(id * 2 + 1, mid + 1, r); 

    tree[id] = max(tree[id * 2], tree[id * 2 + 1]); 
}

int get(int id, int l, int r, int u, int v) {
    if (u > r || v < l) {
        return -1; 
    }

    if (u <= l && r <= v) {
        return tree[id]; 
    }

    int mid = (l + r) / 2;

    int t1 = get(id * 2, l, mid, u, v);         
    int t2 = get(id * 2 + 1, mid + 1, r, u, v); 

    return max(t1, t2); 
}

signed main() {
    cin >> n >> q;

    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    build(1, 1, n); 

    for (int i = 1; i <= q; i++) {
        int a, b;
        cin >> a >> b;

        int ma = get(1, 1, n, a, b); 
        cout << ma << endl; 
    }

    return 0;
}
'''