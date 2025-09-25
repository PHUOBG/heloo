


# kiểm tra xâu đối xứng


'''  
# include <bits/stdc++.h>
using namespace std;


string s;

int main(){
	cin>> s;
	
	
	for ( int i=0; i< s.size(); i++){
		if ( s[i] != s[s.size()-i-1]){
			cout<< "NO";
			return 0;
		}
	}
	
	cout<< "YES";
	
	return 0;
}
'''  



# tìm xâu CON đối xứng dài nhất


'''   
#include <bits/stdc++.h>
using namespace std;

string s;
bool f[1001][1001];

int main() {
    cin >> s;
    int n = s.size();

    memset(f, false, sizeof(f));  

    for (int i = 0; i < n; i++) {
        f[i][i] = true;
    }

    for (int i = 0; i < n - 1; i++) {
        if (s[i] == s[i + 1]) {
            f[i][i + 1] = true;
        }
    }

    for (int k = 2; k < n; k++) {
        for (int i = 0; i < n - k; i++) {
            int j = i + k;
            f[i][j] = f[i + 1][j - 1] && (s[i] == s[j]);
        }
    }

    int res = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i; j < n; j++) {
            if (f[i][j]) {
                res = max(res, j - i + 1);
            }
        }
    }

    cout << res << endl;
    return 0;
}

'''


#  số lần cắt để chia sâu s thành xâu đối xứng



'''     
#include <bits/stdc++.h>
using namespace std;

string s;
int f[1001];

bool check(int i, int j) {
    while (i < j) {
        if (s[i] != s[j]) {
            return false;
        }
        i++;
        j--;
    }
    return true;
}

int main() {
    cin >> s;
    
    int n = s.size();
    
    fill(f, f + n + 1, INT_MAX);
    f[0] = -1; // nho nhat

    for (int i = 0; i < n; i++) {
        for (int j = i; j >= 0; j--) {
            if (check(j, i)) {
                f[i + 1] = min(f[i + 1], f[j] + 1);
            }
        }
    }

    cout << f[n] << endl;

    return 0;
}

'''



# đếm có bao nhiêu con xâu đối xứng

'''
#include <bits/stdc++.h>
using namespace std;

string s;
int f[1001][1001];

int main() {
    cin >> s;
    int n = s.size();


    for (int i = 0; i < n; i++) {
        f[i][i] = 1;
    }

    for (int k = 1; k < n; k++) { // khoang cach tu  i-> j
        for (int i = 0; i < n - k; i++) {
            int j = i + k;
            f[i][j] = f[i][j - 1] + f[i + 1][j] - f[i + 1][j - 1];

            if (s[i] == s[j]) {
                f[i][j] += f[i + 1][j - 1] + 1;
            }
        }
    }

    cout << f[0][n - 1] << endl;

    return 0;
}

'''



# số từ cần thêm để xâu thành xâu đối xứng
'''
#include <bits/stdc++.h>
using namespace std;

string s;
int f[1001][1001];

int main() {
    cin >> s;
    
    int n = s.size();

    for (int i = 0; i < n; i++) {
        f[i][i] = 0; 
    }

    for (int len = 2; len <= n; len++) {
        for (int i = 0; i <= n - len; i++) {
            int j = i + len - 1; 

            if (s[i] == s[j]) {
                f[i][j] = f[i + 1][j - 1];  
            } else {
                f[i][j] = min(f[i + 1][j], f[i][j - 1]) + 1;  
            }
        }
    }
    
    cout <<  n- f[0][n - 1] << endl;

    return 0;
}
'''