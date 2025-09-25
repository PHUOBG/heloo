# lý thuyết


# Thiết lập
# len(a)=n
# D[i]= a[i+1]- a[i] -> len(D)= n-1

'''
#include <bits/stdc++.h>
using namespace std;

int D[100], a[100];


int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int n;
	cin>>n;
	for (int i=0; i<n; i++){
		cin>>a[i];
	}   
	for ( int i=0; i<n-1; i++){
		D[i]= a[i+1]- a[i];
	}
	for ( int i=0; i<n-1; i++){
		cout<<D[i];
	}
	
    return 0;
}
'''

# rebirth : từ mảng D về mảng a
'''
// rebirth
	for ( int i=0; i<n; i++){
		a[i]= a[i+1]- D[i];
	}
'''
# Update:Từ l-> r + thêm x 
# 00000L00R000
# 0000+000-00


# D bắt đầu từ 0-> D[l-1]+=x
#                  D[r]-=x


# D bắt đầu từ 1-> D[l]+=x
#                  D[r+1]-=x


