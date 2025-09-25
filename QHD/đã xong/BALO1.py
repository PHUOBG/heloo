# N và W NHÂN VÀO <= 10^8


################################################################### DẠNG ###############################################
# với mấy bài ko tính hoán vị và chỉ chọn 1 lần a[i]
# mảng 2 chiều
'''
for i in range(n):
    for s in range(1, S+1):
          dp[i][j] = max(dp[i-1][j], dp[i-1][j-a[i]] + v[i])
          '''
# mảng 1 chiều
'''
for i in range(n):
      for s in range(S, 0, -1):
            dp[s] = max(dp[s], dp[s-a[i]] + v[i])
'''


# với bài không tính hoán vị và dùng a[i] nhiều lần
# mảng 2 chiều 
'''
for i in range(n):
    for s in range(0, S+1):
          dp[i][s] = max(dp[i-1][s], dp[i][s-a[i]] + v[i])
          '''
# mảng 1 chiều
'''
for i in range(n):
    for s in range(1, S+1):
            if(s >= a[i]):
                dp[s] = dp[s-a[i]] + v[i]
'''






########################################################### BALO 1 CƠ BẢN ######################################################
# python
'''
n, m = map(int, input().split())
w = []
v = []
for i in range(n):
    a, b = map(int, input().split())
    w.append(a)
    v.append(b)

#  (n+1) x (m+1)
dp = [[0] * (m + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    for j in range(m + 1):
        if j >= w[i - 1]: 
            dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - w[i - 1]] + v[i - 1])
        else:
            dp[i][j] = dp[i - 1][j]

print(dp[n][m])

# Truy Vết
temp=[]
i=n
while( i>0):
    if (dp[i][m]!= dp[i-1][m]):
        temp.append(v[i-1])  # thêm v[i-1] hoặc in ra chỉ số thì là i:)))
        m-=w[i-1]
    i-=1
print(temp)
'''

# C++
'''
#include <bits/stdc++.h>
using namespace std;

int w[10001], v[10001], dp[10001][1001];

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int n, m;
    cin >> n >> m;
    
    for (int i = 1; i <= n; i++) {
        cin >> w[i] >> v[i];
    }
    
    for (int i = 1; i <= n; i++) {
        for (int j = 0; j <= m; j++) {
            if (j >= w[i]) {
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - w[i]] + v[i]);
            } else {
                dp[i][j] = dp[i - 1][j];
            }
        }
    }
    
    cout << dp[n][m] << endl;
    
    // Truy vet
    vector<int> temp;
    int i = n;
    while (i > 0) {
        if (dp[i][m] != dp[i - 1][m]) {
            temp.push_back(v[i]); 
            m -= w[i];
        }
        i -= 1;
    }
    
    for (int i = 0; i < temp.size(); i++) {
        cout << temp[i] << endl;
    }
	    
    return 0;
}
'''



############################# Bài tập ##################################

#https://cses.fi/problemset/task/1635

'''
# include <bits/stdc++.h>
using namespace std;

int n, W;
int a[101];
int dp[1000001];
// dp[i]= so cach tao so tien =i

int main(){
	cin>>n>>W;
	
	for (int i=1; i<= n; i++){
		cin>>a[i];
	}
	dp[0]=1;
	for ( int i=1; i<=W; i++){
		for ( int j=1; j<= n; j++){
			if (a[j] <= i){
				dp[i]=( dp[i]+ dp[i-a[j]]  ) % (1000000000+7);
			}
		}
	}
	cout<<dp[W];
}
''' 


# 
''''
#include<bits/stdc++.h>
using namespace std;

int f[1001][1001];
int w[1001]; int v[1001];

int f1[5005], a[5005];


signed main(){
    // f[i][j] là giá trị lớn nhất mà phần cân nặng j của cái túi chứa đc khi xét tới vật i
    // cái túi chia làm 3 dạng + 1, chọn 1 lần hoặc hữu hạn lần 
    //                         + 2, chọn vô hạn lần ko tính hoán vị
    //                         + 3, chọn vô hạn lần tính hoán vị 


    // Dạng 1 : cái túi chọn 1 lần hoặc hữu hạn lần 
    // Chọn 1 lần:
    // for i 1 -> n:
        // for j 1 -> m:
        //     f[i][j] = max{f[i-1][j], f[i-1][j-w[i]] + v[i]}

    // int n, m;
    // cin >> n >> m;

    // for(int i = 1; i <= n; i++){
    //     cin >> v[i] >> w[i];
    // }

    // for(int i = 1; i <= n; i++){
    //     for(int j = 1; j <= m; j++){
    //         if(j >= w[i]){
    //             f[i][j] = max(f[i-1][j], f[i-1][j-w[i]] + v[i]);
    //         }
    //         else{
    //             f[i][j] = f[i-1][j];
    //         }
    //     }
    // }

    // cout << f[n][m];


    //Dạng 2: chọn vô hạn lần không tính hoán vị 
    // Tổng S

    int n, S; cin >> n >> S;
    for(int i = 1; i <= n; i++){
        cin >> a[i];
    }
    f1[0] = 1;

    for(int i = 1; i <= n; i++){
        for(int j = S; j >= a[i]; j--){
            f1[j] += f1[j-a[i]];
            f1[j] %= 123456789;
        }
    }

    cout << f1[S] << "\n";


}


'''