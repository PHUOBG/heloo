# https://thptchuyen.ntucoder.net/Problem/Details/6962

''' # include <bits/stdc++.h>
using namespace std;
int n;
int a[10001];

void kaka(int k){
	if (k==n){
		for (int i=0; i<n; i++){
			cout<< a[i];
		}
		cout<<endl;
	}else{
		for (int i=0;i< 2; i++){
			a[k]=i;
			kaka(k+1);
		}
	}
}

int main(){
	cin>>n;
	kaka(0);	
}'''
# https://thptchuyen.ntucoder.net/Problem/Details/6968
''' 
# include <bits/stdc++.h>
using namespace std;
int n;
int a[10001];

void kaka(int k){
	if (k==n){
		for (int i=0; i<n; i++){
			cout<< a[i];
		}
		cout<<endl;
	}else{
		for (int i=0;i<=2; i++){
			a[k]=i;
			kaka(k+1);
		}
	}
}

int main(){
	cin>>n;
	kaka(0);	
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/6963
''' # include <bits/stdc++.h>
using namespace std;
int n;
int a[1000001];

bool check( int i, int k){
	for (int j=0; j<k;j++){
		if (a[j]==i){
			return false;
		}
	}
	return true;
}

void kaka(int k){
	if (k==n){
		for (int i=0; i<n; i++){
			cout<< a[i];
		}
		cout<<endl;
	}else{
		for (int i=1;i<=n; i++){
			if (check(i,k)){
				a[k]=i;
				kaka(k+1);
			}
		}
	}
}

int main(){
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    
    
	cin>>n;
	kaka(0);
	return 0;	
}
'''
#https://thptchuyen.ntucoder.net/Problem/Details/9869
'''
# include <bits/stdc++.h>
using namespace std;
int n;
int a[101];

void kaka(int k){
	if (k==n){
		for (int i=0; i<n; i++){
			cout<< a[i];
		}
		cout<<endl;
	}else{
		a[k]=0;
		kaka(k+1);
		if( k==0 || a[k-1]==1){
			a[k]=1;
			kaka(k+1);
		}
	}
}

int main(){
	cin>>n;
	kaka(0);	
}
    '''
#https://thptchuyen.ntucoder.net/Problem/Details/6981
'''
 #include <bits/stdc++.h>
using namespace std;

int n;
char a[21]; 
char s[] = {'A', 'B'};

void kaka(int k) {
    if (k == n) {
        for (int i = 0; i < n; i++) {
            cout << a[i];
        }
        cout << endl;
        return;
    }

    for (int i = 0; i < 2; i++) {
        if ( i==1 && k > 0 && a[k - 1] == 'B') {
            continue;
        }
        a[k] = s[i];
        kaka(k + 1);
    }
}

int main() {
    cin >> n;
    kaka(0);
    return 0;
}
'''
#https://thptchuyen.ntucoder.net/Problem/Details/9795
'''
#include <bits/stdc++.h>
using namespace std;

int n;
int a[10001];
int so_0 = 0, so_1 = 0, res = 0;
int prime[100001];

void bns() {
    fill(prime, prime + 100001, 1);
    prime[0] = prime[1] = 0; 
    for (int j = 2; j * j <= 100001; j++) {
        if (prime[j] == 1) {
            for (int i = j * j; i <= 100001; i += j) {
                prime[i] = 0;
            }
        }
    }
}

void kaka(int k) {
    if (k == n) {
        if (prime[so_1] == 1 && prime[abs(so_0 - so_1)] == 1) {
            res += 1;   
        }
    } else {
        for (int i = 0; i <= 1; i++) {
            a[k] = i;
            if (i == 1) {
                so_1 += 1;
            } else {
                so_0 += 1;
            }
            kaka(k + 1);
            if (i == 1) {
                so_1 -= 1;
            } else {
                so_0 -= 1;
            }
        }
    }
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    bns();
    cin >> n;
    kaka(0);
    cout << res << endl;

    return 0;
}
'''

#https://thptchuyen.ntucoder.net/Problem/Details/9736
'''
# include <bits/stdc++.h>
using namespace std;
int n;
int a[1000001];

bool check( int i, int k){
	for (int j=0; j<k;j++){
		if (a[j]==i){
			return false;
		}
	}
	return true;
}

void kaka(int k){
	if (k==n){
		for (int i=0; i<n; i++){
			cout<< a[i]<<' ';
		}
		cout<<endl;
	}else{
		for (int i=1;i<=n; i++){
			if (check(i,k)){
				a[k]=i;
				kaka(k+1);
			}
		}
	}
}

int main(){
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    
    
	cin>>n;
	kaka(0);
	return 0;	
}'''

#https://thptchuyen.ntucoder.net/Problem/Details/9872
''' 
#include <bits/stdc++.h>
using namespace std;

int n;
int a[21];
int res = 0;

void kaka(int k, int count01) {
    if (k == n) {
        for (int i = 0; i < n; i++) {
            cout << a[i];
        }
        cout << endl;
        res++;
    } else {
        a[k] = 0;
        kaka(k + 1, count01);

        if (k == 0 || a[k - 1] == 1) {
            a[k] = 1;
            kaka(k + 1, count01);
        } else if (a[k - 1] == 0 && count01 == 0) {
            a[k] = 1;
            kaka(k + 1, count01 + 1);
        }
    }
}

int main() {
    cin >> n;
    kaka(0, 0);
    cout << res << endl;
    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/8270
'''
#include <bits/stdc++.h>
using namespace std;

int n;
int a[25];
int res = 0;
vector<int> tong;
void kaka(int k) {
    if (k == n) {
        for (int i = 0; i < n; i++) {
            tong.push_back(a[i]);
        }
        res++;
    } else {
        a[k] = 0;
        kaka(k + 1);

        if (k == 0 || a[k - 1] == 0) {
            a[k] = 1;
            kaka(k + 1);
        }
    }
}

int main() {
    cin >> n;
    kaka(0);
    cout << res << endl;
    int dem=0;
    for (int j=0;j<=n*res-1 ; j++){
    	cout<<tong[j];
    	dem+=1;
    	if (dem==n){
    		cout<<endl;
    		dem=0;
		}
	}
    return 0;
}
'''
# https://thptchuyen.ntucoder.net/Problem/Details/8394
''''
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
}'''