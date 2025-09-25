# bài 1:
''' 
#include <bits/stdc++.h>
using namespace std;

int n;

bool check(int x) {
    int q = sqrt(x);
    return (q * q == x);
}

int main() {
    cin >> n;

    int x = sqrt(n);
    bool ch = true;

    for (int i = 1; i <= x && ch == true; i++) {
        for (int j = 1; j <= x && ch == true; j++) {
            for (int z = 1; z <= x && ch == true; z++) {
                int kaka = n - ((i * i) + (j * j) + (z * z));
                if (check(kaka) && kaka > 0 && sqrt(kaka) > 1) {
                    cout << i << ' ' << j << ' ' << z << ' ' << sqrt(kaka) << endl;
                    ch = false;
                }
            }
        }
    }

    if (ch == true) {
        cout << -1 << endl;
    }

    return 0;
}
'''


# bài 2
# 8
# abbababa
'''

# include <bits/stdc++.h>
using namespace std;

int n;
int res;
int dem=0;
map<int,int> m;


int main(){
	cin>> n;
	m[0]=1;
	for ( int i=1; i<= n; i++){
		char s;
		cin>> s;
		if ( s=='a' ){
			dem+=1;
		}else{
			dem-=1;
		}
		if ( m.find(dem) != m.end()){  // map neu ko find thay tra ve m.end-> != m.end= tim thay
			res+= m[dem];  
		}
		
		m[dem]+=1;
	}
	cout<<res<<endl;
	
	
}
'''

# bài 3:

6
2 3 2 3 3 2
1 2
1 3
1 4
3 5
3 6