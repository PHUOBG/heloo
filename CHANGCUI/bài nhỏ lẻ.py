# mật khẩu mạnh
'''   
# include <bits/stdc++.h>

using namespace std;

int n;
string s;
int dem_so=0, dem_hoa=0, dem_thg=0;
int res=0;
int l=0;
int main(){
	cin>>n;
	cin>>s;
	for (int i=0; i<n; i++){
		if ( islower(s[i])) dem_thg+=1;
		if (isupper(s[i])) dem_hoa+=1;
		if (isdigit(s[i])) dem_so+=1;
		
		
		if (i-l+1>=5){
			if (dem_thg>0 && dem_hoa>0 && dem_so>0){
				res+=( n-i);
			}
			if ( islower(s[i])) dem_thg-=1;
			if (isupper(s[i])) dem_hoa-=1;
			if (isdigit(s[i])) dem_so-=1;
			l+=1;
		}
	}
	
	cout<<res<<endl;
}
'''
''' 
#include <bits/stdc++.h>
using namespace std;

int n;
string S;
int thg[1000001], hoa[1000001], so[1000001];
int t[1000001], h[1000001], d[1000001];
int res = 0;

bool check(int l, int r) {
    int p = t[r] - t[l - 1];
    int o = h[r] - h[l - 1];
    int u = d[r] - d[l - 1];
    return (p > 0) && (o > 0) && (u > 0) && (r- l + 1) >= 5;
}

int main() {
	
	ios_base::sync_with_stdio(NULL);
    cin.tie(NULL);
    cout.tie(NULL);
    cin >> n;
    cin >> S;
    S = "0" + S; 

    for (int i = 1; i <= n; i++) {
        if (islower(S[i])) {
            thg[i] = 1;
        } else {
            thg[i] = 0;
        }

        if (isupper(S[i])) {
            hoa[i] = 1;
        } else {
            hoa[i] = 0;
        }

        if (isdigit(S[i])) {
            so[i] = 1;
        } else {
            so[i] = 0;
        }

        t[i] = t[i - 1] + thg[i];
        h[i] = h[i - 1] + hoa[i];
        d[i] = d[i - 1] + so[i];
    }

    for (int j = 1; j <= n-4; j++) {
        int l = j + 4;
        int r = n;
        int yes = -1;
        while (l <= r) {
            int mid = (l + r) / 2;
            if (check(j, mid)) {
                yes = mid;
                r = mid - 1;
            } else {
                l = mid + 1;
            }
        }
        if (yes != -1) {
            res += n - yes + 1;
        }
    }
    cout << res << endl;
    return 0;
}

'''



#  https://thptchuyen.ntucoder.net/Problem/Details/8281


