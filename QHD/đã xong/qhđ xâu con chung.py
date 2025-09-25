'''   
# include<bits/stdc++.h>
using namespace std;


int n;
int a[10001];
int b[10001];
int f[10003][10003];

int main(){
	
	cin>>n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	
	}
	
	for ( int i=1; i<= n; i++){
		b[i]= a[n-i+1];
	}
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= n; j++){
			if ( a[i]== b[i]) {
				f[i][j]= f[i-1][j-1]+1;
			}else{
				f[i][j]= max( f[i-1][j], f[i][j-1]);
			}
		}
	}
	
	cout<< n-f[n][n]<<endl;
}
'''






# code chung 

'''

for ( int i=1; i<= n( len(a) ); i++){
		for ( int j=1; j<= m( len(b)  ); j++){
			if ( a[i]== b[i]) {
				f[i][j]= f[i-1][j-1]+1;
			}else{
				f[i][j]= max( f[i-1][j], f[i][j-1]);
			}
		}
	}
 
 
 độ dài xâu con chung dài nhất : f[n][m];
 
 
'''
# truy vết

'''   
#include<bits/stdc++.h>
using namespace std;

int n;
int a[10001];
int b[10001];
int f[10003][10003];

int main() {
    cin >> n;

    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    for (int i = 1; i <= n; i++) {
        b[i] = a[n - i + 1];
    }

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            if (a[i] == b[j]) {
                f[i][j] = f[i - 1][j - 1] + 1;
            } else {
                f[i][j] = max(f[i - 1][j], f[i][j - 1]);
            }
        }
    }

    string res = "";

    for (int x = n, y = n; x > 0 && y > 0;) {
        if (a[x] == b[y]) {
            res += to_string(a[x]) + " "; // Thêm số vào chuỗi kết quả
            x--;
            y--;
        } else {
            if (f[x - 1][y] > f[x][y - 1]) {
                x--;
            } else {
                y--;
            }
        }
    }

    reverse(res.begin(), res.end());  // Đảo ngược chuỗi kết quả để đúng thứ tự
    cout << res << endl;
    cout << n - f[n][n] << endl;  // Số phần tử cần xóa để trở thành chuỗi đối xứng

    return 0;
}

'''


