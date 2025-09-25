# https://thptchuyen.ntucoder.net/Problem/Details/4632
'''
#include <bits/stdc++.h>
using namespace std;


int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int n;
	cin>>n;
	int a[n];
	int max_i[n+1];
	int max_j[n+1];
	int res=-10000000;
	max_i[0]=0;
	max_j[0]=0;
	
	for (int i=0; i<n; i++){
		cin>>a[i];
		max_i[i+1]=0;
		max_j[i+1]=0;
	}
	for (int i=0; i<n; i++){
		max_i[i]= max( max_i[i-1], a[i]);
	}
	max_j[1]= max_i[0]+a[1];
	for (int i=1; i<n; i++){
		max_j[i]= max( max_j[i-1],a[i] + max_i[i-1]);
	}
	for (int i=2; i<n; i++){
		res= max( res,max_j[i-1]- a[i] );
	}
	cout<< res;

    
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/4633
''' 
# include <bits/stdc++.h>
using namespace std;

int main(){
    ios_base::sync_with_stdio(NULL);
    cin.tie(NULL);
    cout.tie(NULL);
    int n;
    cin>>n;
    int a[n];
    int s[n];
    for (int i=0; i<n; i++){
        cin>>a[i];
    }
	for (int i=0; i<n; i++){
		s[i]= s[i-1]+a[i];

	}
	
    int mi=1000000,ma=a[0];

    for (int i=0; i<n;i++){ 
        ma= max(ma,s[i]-mi);
        mi=min(mi,s[i]);
    }


    cout<<ma;
    
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/4662
'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    cin >> n;
    int a[n];
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }

    long long s[n];
    for (int i = 1; i <= n; i++) {
        s[i] = s[i - 1] + a[i - 1];
    }

    long long res = 1000000000;

    for (int i = 1; i < n; i++) {
        res = min(res, abs(s[i] - (s[n]-s[i])));
    }

    cout << res << endl;
    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/5736
''' 
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    cin >> n;
    int a[n];
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }

    long long s[n];
    for (int i = 1; i <= n; i++) {
        s[i] = s[i - 1] + a[i - 1];
    }
	int k;
	cin>>k;
	
    for (int i=1; i<=k; i++){
    	int l,r;
    	cin>> l>>r;
    	cout<<s[r]- s[l-1]<<endl;
	}
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/4669
'''
n,m= map(int, input().split())
a= input()
b= input()
dp=[ ([0]* (n+1)) for i in range(0,m+1)]
for i in range(m):
    for j in range(n):
        if (b[i]== a[j]):
            dp[i+1][j+1]= dp[i][j]+1
        else:
            dp[i+1][j+1]= max( dp[i+1][j], dp[i][j+1])
print(dp[m][n])
'''
'''
# include <bits/stdc++.h>
using namespace std;

int dp[10001][10001];

int main() {
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);
    int n, m;
    cin >> n >> m;
    string a, b;
    cin >> a >> b;

    for (int i = 0; i < m; ++i) {
        for (int j = 0; j < n; ++j) {
            if (b[i] == a[j]) {
                dp[i + 1][j + 1] = dp[i][j] + 1;
            } else {
                dp[i + 1][j + 1] = max(dp[i + 1][j], dp[i][j + 1]);
            }
        }
    }

    cout << dp[m][n] << endl;

    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/9759
'''
#include <bits/stdc++.h>
using namespace std;

bool bns(long long s[], int x, long long k, int n) {
    int l = 0;
    int r = n;
    while (l <= r) {
        int mid = (l + r) / 2;
        if (s[mid] - s[x] == k) {
            return true;
        } else if (s[mid] - s[x] > k) {
            r = mid - 1;
        } else {
            l = mid + 1;
        }
    }
    return false;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    long long k;
    cin >> n >> k;
    
    int a[n];
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }

    long long s[n + 1];
    s[0] = 0;
    for (int i = 1; i <= n; i++) {
        s[i] = s[i - 1] + a[i -1];
    }

    int dem = 0;
    for (int i = 0; i < n; i++) {
        if (bns(s, i, k, n)) {
            dem++;
        }
    }

    cout << dem << endl;
    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/4694
'''
# include <bits/stdc++.h>
using namespace std;

int main() {
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);
	
	long long x;
	cin>>x;
	long long fic[100];
	fic[0]=1;
	fic[1]=1;
	int dem=2;
	while ( true){
		long long temp = fic[dem-1]+ fic[ dem-2];
		if (temp >1e9){
			break;
		}
		fic[dem]= temp;
		dem+=1;
	}
	int res=0;
	int kaka= dem-1;
	while ( x> 0){
		if ( fic[kaka]<= x){
			x-=fic[kaka];
			res+=1;
		}
		kaka-=1;
	}

	cout<<res<<endl;
	return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/4679
'''
n,k= map( int, input().split())
a=[]
for i in range(n):
    a.append(int(input()))
for i in range(k):
    x,y= map(int,input().split())
    print(a[(x-1):(y)].count(1),a[(x-1):(y)].count(2),a[(x-1):(y)].count(3))
'''
'''
n, k = map(int, input().split())
dp = [[0, 0, 0] for _ in range(n + 1)]
x = 0
y = 0
z = 0
for i in range(1, n + 1):
    kaka = int(input())
    if kaka == 1:
        x += 1
    elif kaka == 2:
        y += 1
    else:
        z += 1
    dp[i] = [x, y, z]

for i in range(k):
    a,b= map(int,input().split())
    print(dp[b][0]- dp[a-1][0],dp[b][1]- dp[a-1][1],dp[b][2]- dp[a-1][2] )
'''
'''
#include <bits/stdc++.h>
using namespace std;

int main() {
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);
    int n, k;
    cin >> n >> k;
    int dp[n + 1][3] = {0};
    int x = 0, y = 0, z = 0;
    for (int i = 1; i <= n; ++i) {
        int kaka;
        cin >> kaka;
        if (kaka == 1) {
            x++;
        } else if (kaka == 2) {
            y++;
        } else {
            z++;
        }
        
        dp[i][0] = x;
        dp[i][1] = y;
        dp[i][2] = z;
    }

    for (int i = 0; i < k; ++i) {
        int a, b;
        cin >> a >> b;
        cout <<dp[b][0] - dp[a - 1][0]<< " " << dp[b][1] - dp[a - 1][1]<< " " <<dp[b][2] - dp[a - 1][2]<< endl;
    }

    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/10980
'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    cin >> n;
    vector<int> y(n);
    for (int i = 0; i < n; i++) {
        cin >> y[i];
    }

    if (n == 1) {
        cout << 0 << endl;
        return 0;
    }
    
    int dp[n];
    dp[0] = 0;
    dp[1] = abs(y[1] - y[0]);

    for (int i = 2; i < n; i++) {
        dp[i] = min(dp[i-1] + abs(y[i] - y[i-1]), dp[i-2] + 3 * abs(y[i] - y[i-2]));
    }

    cout << dp[n-1] << endl;
    return 0;
}
'''
# 