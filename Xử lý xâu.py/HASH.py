# tìm kiếm các vị trí xuất hiện của một chuỗi con y trong chuỗi chính x


# abc
# bc
#-> từ vị trí thứ 2( bc)

'''    
# include <bits/stdc++.h>
using namespace std;

# define int long long

const int base =31;

const int MOD=1000000007;
string x,y;

int hashY=0;
int f[10001], po[10001];


int getHash( int l, int r){
	// tra ve gia tri hash cua doan chuoi tu vi tri l den r
	return ( f[r]- f[l-1]* po[r-l+1]+ 1LL*MOD*MOD) %MOD;
}

signed main(){
	cin>> x>>y;
	int n= x.length();
	int m= y.length();
	
	x= ' '+ x;
	y= ' '+ y;
	
	po[0]=1;  
	
	for ( int i=1; i<= m; i++){
		po[i]= ( po[i-1]*base) % MOD;
	}
	for ( int i=1; i<= m; i++){
		hashY= ( hashY* base + y[i]- 'a'+1)%MOD;
	}
	
	for ( int i=1; i<= n; i++){
		f[i]= ( f[i-1]*base + x[i]- 'a' +1)  %MOD;
	}
	
	for ( int i=1; i+m-1 <= n; i++){// So sánh giá tri hash cua y voi doan con cua x bat dau tu i
		
		if ( hashY== getHash(i, i+m-1)){
			cout<< i<<' ';
		}
	}
	
	
	
	
}
'''

# tìm độ dài của chuỗi con dài nhất xuất hiện ít nhất k lần trong một chuỗi s

''' 
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int base = 31;
const int MOD = 1000007;

string s;
int k;

int f[100001], po[100001];
int Value[1000007];

// tính hash của đoạn chuỗi từ l đến r
int getHash(int l, int r){
    return (f[r] - f[l-1] * po[r-l+1] + 1LL*MOD*MOD) % MOD;
}
// kiểm tra xem có xuất hiện k lần không
bool check(int x, int len){
    
    for(int i = 0; i <= 1000007; i++){
        Value[i] = 0;
    }

    for(int i = 1; i + x - 1 <= len; i++){
        int hash = getHash(i, i + x - 1);
        Value[hash]++;

        if(Value[hash] >= k){
            return true;
        }
    }

    return false;
}

signed main(){
    int ans = 0;
    cin >> s >> k;
    int len = s.length();
    s = ' ' + s;

    po[0] = 1;
    for(int i = 1; i <= len; i++){
        po[i] =  po[i-1] * base % MOD;
    }

    for(int i = 1; i <= len; i++){
        f[i] = (f[i-1] * base + s[i] - 'a' + 1) % MOD;
    }

    int l = 1, r = len;
    // dùng tìm kiểm nhị phân để tìm độ dài tối đa của chuỗi mà xuất hiện k lần
    while(l <= r){
        int mid = (l + r)/2;
        if(check(mid, len)){
            ans = mid;
            l = mid + 1;
        }
        else{
            r = mid - 1;
        }
    }

    cout << ans << "\n";
}
''' 