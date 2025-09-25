# bài 1:

'''# include <bits/stdc++.h>
using namespace std;

int n;

int main(){
	
	
	cin>> n;
	
	int ma_x=-1e8, ma_y=-1e8;
	int mi_x=1e8, mi_y=1e8;
	
	for (int i=1; i<= n; i++){
		int a,b;
		cin>> a>>b;
		ma_x= max( ma_x,a);	
		ma_y= max( ma_y,b);	
		mi_x= min( mi_x, a);
		mi_y= min( mi_y, b);

	}
	
	int res= max( ma_x- mi_x, ma_y-mi_y);
	
	cout<< res*res<<endl;
	
	
}

'''

# bài 2:
'''
	
#include <bits/stdc++.h>
using namespace std;

int p, q;

vector<set<int>> pt(int n) {
    vector<set<int>> temp(n + 1); 

    for (int i = 2; i <= n; i++) {
        if (temp[i].empty()) {  
            for (int j = i; j <= n; j += i) {
                temp[j].insert(i);  
            }
        }
    }

    return temp;
}

int main() {
    cin >> p >> q;

    vector<set<int>> prime = pt(q);

    int dem = 0;

    for (int i = p; i <= q; i++) {
        for (int j = i + 1; j <= q; j++) {
            if (prime[i] == prime[j]) {  
                dem++;
            }
        }
    }

    
    cout << dem << endl;

    return 0;
}

'''


