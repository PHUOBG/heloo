# https://thptchuyen.ntucoder.net/Problem/Details/6852
'''
#include <bits/stdc++.h>
using namespace std;

int F[2][1000001];
int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    cin>>n;
    string s;
    cin>>s;
    
    s=" "+s;
    
    for (int i=1; i<=n; i++){
    	// Thiet lap 0= A; 1= B bang 1000001
    	F[0][i]= 1e6+1;
    	F[1][i]= 1e6+1;
	}
	
	for (int i=1; i<=n; i++){
        //F[0][i] : biến (1-> i) thành A
		// F[0][i-1]+  (s[i] == 'B'): biến (i-1) thành A và kiểm tra xem i=B thì đổi thành A luôn
        // F[1][i-1] +1 :  biến (i-1) thành B và +1 vì sẽ biến i thành A,  mà nếu i=B-> ừ +1 đúng cmn rồi còn nếu i=A  thì cũng
        // cộng 1 vì đã biến (i-1) thành B thì kiểu gì i cũng thành B... tạm hiểu là như thế
		F[0][i]= min( F[0][i-1]+  (s[i] == 'B'), F[1][i-1] +1 ); 
		// TH2'
		F[1][i]= min( F[1][i-1]+ (s[i]=='A'), F[0][i-1]  +  1  );		
	}
	cout<< F[0][n]<<endl;
    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/6849   ( BTVN)
'''
m= int(input())
n=int(input())
a=[]
b=[]
for i in range(m):
    x= int(input())
    if (x%2==0):
        a.append(x)
    else:
        b.append(x)
c=[]
d=[]
for i in range(n):
    x= int(input())
    if (x%2==0):
        c.append(x)
    else:
        d.append(x)
a.sort()
b.sort()
c.sort()
d.sort()
print(max( (len(set(a+c))), (len(set(b+d)))))
'''




'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int m, n;
    cin >> m >> n;
    int a[m], b[n];
    for (int i = 0; i < m; i++) {
        cin >> a[i];
    }
    for (int i = 0; i < n; i++) {
        cin >> b[i];
    }
    
  
    int dp[m + 1][n + 1];
    memset(dp, 0, sizeof(dp)); 

    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            dp[i][j] = max(dp[i-1][j], dp[i][j-1]); // max giua bo a[i] và b[j]
            if (a[i-1] == b[j-1]) {
                if (i > 1 && j > 1) {
                    dp[i][j] = max(dp[i][j], dp[i-2][j-2] + 1); // lay dp[i-2][j-2] + 1(dp[i-1][j-1])
                } else {
                    dp[i][j] = max(dp[i][j], 1); // neu i,j <= 1 -> auto lay dp[i][j] -> +1
                }
            }
        }
    }

    cout << dp[m][n];
    return 0;
}
'''
#  https://thptchuyen.ntucoder.net/Problem/Details/9829

'''
# include <bits/stdc++.h>
using namespace std;
 
int n;
long long a[2*100001];
int b[4];
long long f[2*100001][4];
int main(){
	cin>>n;
	for (int i=1; i<= n; i++){
		cin>>a[i];
	}
	for (int i=0; i<=n; i++){
		f[i][1]= f[i][2]= f[i][3]= -1e5;
	}
	cin>> b[1]>> b[2]>>b[3];
	
	for (int i=1;i<= n; i++){
		for (int j=1; j<= min(3,i) ;j++){ 
			f[i][j]= max( f[i-1][j], f[i-1][ j-1]+ a[i]*b[j]);  // f[i][j] với i là mảng a còn j là bảng b
		}
	}
	cout<<f[n][3];
}'''