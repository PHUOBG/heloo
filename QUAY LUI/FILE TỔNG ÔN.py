# Một số bài toán điển hình



# Hoán Vị

'''


#include<bits/stdc++.h>
using namespace std;

int n;
vector<int> a(1001, 0);

bool check(int i, int k) {
    for (int j = 1; j < k; j++) {
        if (a[j] == i) {
            return false;
        }
    }
    return true;
}

void hv(int k) {
    if (k == n + 1) { 
        for (int i = 1; i <= n; i++) {
            cout << a[i] << " ";
        }
        cout << endl;
    } else {
        for (int i = 1; i <= n; i++) {
            if (check(i, k)) {
                a[k] = i;
                hv(k + 1);
            }
        }
    }
}

int main() {
    n = 2;
    hv(1); 
    return 0;
}



'''


# tổ hợp chập k của một mảng



 
'''  
#include <bits/stdc++.h>
using namespace std;



void tohop(int a[], int b[], int l, int k, int n, int& index, int ketqua[][2]) {
    if (k == 0) {
        for (int i = 0; i < 2; i++) {
            ketqua[index][i] = b[i];
        }
        index++;
    } else {
        for (int i = l; i < n; i++) {
            b[2 - k] = a[i];
            tohop(a, b, i + 1, k - 1, n, index, ketqua);
        }
    }
}

int main() {
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    const int n = 3;
    int a[n] = {1, 2, 3};
    const int k = 2;
    int b[k];
    int ketqua[3][k];
    int index = 0;

    tohop(a, b, 0, k, n, index, ketqua);

    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < k; j++) {
            cout << ketqua[i][j] << " ";
        }
        cout << endl;
    }

    return 0;
}  
'''



#  tổ hợp chập
'''
# include <bits/stdc++.h>
using namespace std;

int n;
long long k;
int s[21];
long long dem=0;

void kaka(int l, long long tong){
	if ( tong==k){
		dem+=1;
		return ;
	}
	if (l==n || tong >k){
		return ;
	}
	kaka(l+1, tong+s[l]);
	kaka(l+1, tong);
}
int main(){
	cin>>n>>k;
	for (int i=0; i<n; i++){
		cin>>s[i];
	}
	kaka(0,0);
	cout<<dem<<endl;
}
'''



