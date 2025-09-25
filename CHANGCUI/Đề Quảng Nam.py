# bài 1:

''' 
# include <bits/stdc++.h>
using namespace std;

int q,x;
int main(){
	
	
		
	cin>> q;
	if ( q<= 100001){
		
		int N=1000001;
		vector<int> C(N+3,1);
		for ( int i=2; i*i<= N;i++){
			for ( int j=i*i; j<= N; j+=i){
				C[j]+=i;
				if ( i*i!= j){
					C[j]+=j/i;
				}
			}
		}
		
		for ( int i=1; i<= q; i++){
			cin>> x;
			cout<< C[x] + x<<' ';
		}
	}else{
		for ( int i=1; i<= q; i++){
			cin>> x;
			
			int res=1;
			for ( int i=2; i*i<= x; i++){
				int dem=0;
				while ( x%i==0){
					dem+=1;
					x/=i;
				}
				if ( dem!=0){
					res*= (pow(i, dem + 1) - 1) / (i - 1);
				}
			}
			if (x>1){
				res*= (pow(x, 2) - 1) / (x - 1);
			}
			
			
			cout<<res<<' ';
		}
	}
	
	
}
''' 
# code sửa
'''   
#include <bits/stdc++.h>

using namespace std;

#define int long long
int l = 1e18, r = -1e18;

int q, a[1000001];
int s[1000001];

void sang(int l, int r) {
    for (int i = 2; i * i <= r; i++) {
        for (int j = max(i * i, ((l - 1) / i + 1) * i); j <= r; j += i) {   //  i*i là bội số nhỏ nhất của i bắt đầu từ i * i.
  // ((L - 1)/i + 1) * i là cách xác định số nhỏ nhất trong khoảng [L, R] bội của i. Nó đảm bảo rằng sẽ bắt đầu từ bội số đầu tiên của i lớn hơn hoặc bằng L.
            s[j - l] += i;
            if (i * i != j) {
                s[j - l] += j / i;
            }
        }
    }
}

signed main() {
    cin >> q;
    for (int i = 1; i <= q; i++) {
        cin >> a[i];
        l = min(l, a[i]);
        r = max(r, a[i]);
    }

 

    sang(l, r);

    for (int i = 1; i <= q; i++) {
        if (a[i] != 1) {
            cout << s[a[i] - l] + a[i] + 1 << endl;
        } else {
            cout << 1 << endl;
        }
    }
}

'''




# bài 2
'''
n = int(input())
s = input()
k = int(input())
a = []

dic = {}

for x in s:
    if x.isdigit():
        num = int(x)
        a.append(num)
        if num in dic:
            dic[num] += 1
        else:
            dic[num] = 1

res = 0

for x in a:
    temp = k - num
    if temp in dic:
        res += dic[temp]
if ( res%2==0):
    print( res//2)
else:
    print( res//2 +1)




'''
# 8
# 5ab2c5xy3 4a3c13d-6


#  bài 3:

'''
# include <bits/stdc++.h>
using namespace std;

const int MOD= 1e9+7;


int n,s,q;
int a[1000001];
int dem[1000001], dp[1000001];


int main(){
	cin>> n>> s>> q;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	dem[0]=1;
	
	for ( int i=1; i<= n; i++){
		for ( int j=s; j>= a[i]; j--){
			if  ( dp[j]< dp[j-a[i]]+ a[i]){
				dp[j]= dp[j-a[i]]+ a[i];
				dem[j]= dem[j-a[i]];
			}else if ( dp[j]== dp[j- a[i]]+a[i]) {
				dem[j] += dem[j-a[i]];  
			}
		}
	}
	
	int res=0;
	for ( int j=0; j<= s; j++){
		res= max( res, dp[j]);
	}
	cout<< res<<endl;
	if( q==2){
		cout<< dem[res] %MOD;
	}
}
'''
''' 
# include<bits/stdc++.h>
using namespace std;

# define int long long
const int M=1e9+7;

int n,s;
int q;

int f[50001], a[50001];

signed main(){
	cin>>n>> s>>q;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	f[0]=1; // so cach tao thanh j
	for ( int i=1 ; i<= n; i++){
		for ( int j=s; j>=0; j--){
			if ( j>= a[i]){
				( f[j]+= f[j-a[i]] ) %= M;
			}
		}
	}
	
	for ( int i=s; i>= 0; i--){
		if ( f[i]){
			cout<<i<<endl;
			if ( q==2){
				cout<< f[i]<<endl;
			}
			break;
		}
	}
}

''''


# bài 4:

'''
# include <bits/stdc++.h>
using namespace std;

int dx[4]= {1,-1,0,0};
int dy[4]= {0,0,1,-1};

int n,s;
set<pair<int,int>> adj;

int main(){
	cin>> n>>s;
	for ( int i=1; i<= n; i++){
		int x,y;
		cin>> x>> y;
		adj.insert({x,y});
	}
	
	set<pair<int, int>> visited;
	
	queue<pair<pair<int,int>, int>>q ;
	
	q.push( {{0,0}, 0});
	
	visited.insert({0,0});
	
	while ( !q.empty()){
		auto x= q.front();
		q.pop();
		auto vi_tri= x.first;
		auto step= x.second;
		
		if ( step<s){
			for ( int i=0; i< 4; i++){
				int nx= vi_tri.first+ dx[i];
				int ny=  vi_tri.second+ dy[i];
				
				if ( abs(nx)+ abs(ny)<=s && !visited.count( {nx, ny})  && !adj.count({nx, ny})){
					visited.insert({nx, ny});
					q.push( {  {nx,ny}, step+1});
				}
			}
		}
		
		
		
		
	}
	cout<<visited.size()<<endl;
}



'''





