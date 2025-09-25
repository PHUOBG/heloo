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