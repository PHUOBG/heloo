# ĐỐI VỚI N BÌNH THƯỜNG CỠ 100, 10^3. Wi CỰC LỚN CỠ 10^9 CÒN Vi THÌ CỠ 10^3

# CODE nguyên zin

'''  
# include <bits/stdc++.h>
using namespace std;

int n,W;

int v[101], w[101];

long long dp[101][100001];
int res;

signed main(){
	cin>>n>>W;
	
	for (int i=1; i<= n; i++){
		cin>> w[i]>> v[i];
	}
	
	for (int i=0; i<=n; i++){
		for (int j=0; j<=100000; j++){
			dp[i][j]= 1e18;
		}
	}
	
	dp[0][0]= 0;
	
	for (int i=1; i<= n; i++){
		for (int j=0; j<= 100000; j++){
			if (j>= v[i]){
				dp[i][j]= min(dp[i-1][j], dp[i-1][j-v[i]]+ w[i]);
			}else{
				dp[i][j]= dp[i-1][j];
			}
		}
	}
	
	for ( int i=0; i<= 100000; i++){
		if (dp[n][i]<= W){
			res= max(res, i);
		}
	}
	cout<<res<<endl;
	
	
	// Truy vet
	vector<int> temp;
	int i=n, j=res;
	while (i>0 && j>0){
		if (dp[i][j] != dp[i-1][j]) {
			temp.push_back(v[i]);
			j-=v[i];
		}
		i-=1;
	}
	for (int i=temp.size()-1; i>=0; i--){
		cout<<temp[i]<<endl;
	}
	return 0;
	
}
'''

