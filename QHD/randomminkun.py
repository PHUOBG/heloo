# https://codeforces.com/problemset/problem/455/A?__cf_chl_tk=Fqo2sZ.1wudsMCjJ5slA3eQglACqrySGxlEoyM43HtM-1720715065-0.0.1.1-7060

'''
# include <bits/stdc++.h>
using namespace std;
 
int n;
int a[100001];
map<int,int> mp;
int ma=0;
int f[100001];
int main(){
  	
	cin>>n;
	for (int i=1; i<=n; i++){
		cin>>a[i];
		mp[a[i]]+=1;
		ma= max( ma, a[i]);
	}
	f[1]= mp[1];
	
	for (int i=2; i<=ma; i++){
		f[i]= max( f[i-1], f[i-2]+  i*mp[i]);  // nếu lấy i-1 thì vị trí i sẽ bị xóa, nếu lấy i-2 thì có thể lấy vị trí i đc
	}
	cout<<f[ma]<<endl;
	
	
}'''