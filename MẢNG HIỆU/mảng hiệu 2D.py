# Lý thuyết

# code nguyên chất


'''
#include <bits/stdc++.h>
using namespace std;

int n, m;
int a[101][101];
int D[101][101];
int sum[101][101]; 
//   c1 c2
//  |+| | |-|
//r1| | | | |
//r2| | | | |
//  |-| | |+|
void update(int r1, int c1, int r2, int c2, int x) {
    D[r1][c1] += x;
    D[r2 + 1][c1] -= x;
    D[r1][c2 + 1] -= x;
    D[r2 + 1][c2 + 1] += x;
}
// F(D(a))= a
void change() {    // biến D thành a ban đầu
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            sum[i][j] = sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1] + D[i][j];  // tính prefixsum của D
            a[i][j] = sum[i][j]; //  a bằng frefixsum của D
            
            cout << a[i][j] << ' ';
        }
        cout << "\n";
    }
}

int main() {
    cin >> n >> m;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            cin >> a[i][j];
        }
    }

                                                                
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            D[i][j] = a[i][j] - a[i][j - 1] - a[i - 1][j] + a[i - 1][j - 1];    //  2.a[i][j] -( a[i][j - 1] + a[i - 1][j] - a[i - 1][j - 1] + a[i][j]  ) -> 2. a[i][j] - F(a)
        }                                                                      // <=> 2.a[i][j] - a[i][j - 1] - a[i - 1][j] + a[i - 1][j - 1] - a[i][j] 
    }                                                                         //  <=>  a[i][j] - a[i][j - 1] - a[i - 1][j] + a[i - 1][j - 1]
    
    update(1, 1, 2, 2, 2);
    change(); 
                             
    return 0;
}

'''


# Bài tập
# https://luyencode.net/post/17-de-thi-hsg-tin-hoc-12-hanoi-2023-2024
'''
#include <bits/stdc++.h>

using namespace std;

int n, m, d, k, res;
int a[1001][1001];
char s[1001][1001];
int D[1001][1001];
int sum[1001][1001]; 
// update đoạn (x,y) và (p,q) lên x
void update(int r1, int c1, int r2, int c2, int x){
    D[r1][c1] += x;
    D[r2 + 1][c1] -= x;
    D[r1][c2 + 1] -= x;
    D[r2 + 1][c2 + 1] += x;
}
// biến D thành a
void change(){
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            sum[i][j] = sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1] + D[i][j];
            a[i][j] = sum[i][j];
        }
    }
}

int main() {
    cin >> n >> m >> d >> k;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            cin >> s[i][j];
        }
    }


    update(1 - d, 5 - d, 1 + d, 5 + d, 1);
    for(int i = 1; i <= n; i++){
        for(int j = 1; j <= m; j++){
            if(s[i][j] == 'M'){
                int x = i - d; int y = j - d;
                int z = i + d; int k = j + d;
                if(x < 1){
                    x = 1;
                }
                if(z > n){
                    z = n;
                }
                if(y < 1){
                    y = 1;
                }
                if(k > n){
                    k = n;
                }
                update(x, y, z, k, 1);
            }
        }
    }

    change();

    for(int i = 1; i <= n; i++){
        for(int j = 1; j <= m; j++){
            if(s[i][j] == 'P' && a[i][j] >= k){
                res++;
            }
        }
    }

    cout << res << "\n";


}
'''











