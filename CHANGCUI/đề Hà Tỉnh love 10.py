# câu 1:


'''  
#include <bits/stdc++.h>
using namespace std;

int prime[1000001];
int n,t;

void pr() {
    fill(prime, prime + 1000001, 1);
    prime[1] = 0;
    for (int i = 2; i * i <= 1000001; i++) {
        if (prime[i] == 1) {
            for (int j = i * i; j <= 1000001; j += i) {
                prime[j] = 0;
            }
        }
    }
}

int tinh(int x) {
    int tong = 0;
    while (x > 0) {
        tong += (x % 10 )* (x % 10);
        x /= 10;
    }
    return tong;
}

int main() {
    pr();
    
    cin >> t;
    
    for (int i = 1; i <= t; i++) {
        cin >> n;
        n++;
        while (true) {
            if (prime[tinh(n)] == 1) {
                cout << n << endl;
                break;
            } else {
                n++;
            }
        }
    }
    
    return 0;
}

'''

# bài 2:


'''     
# include <bits/stdc++.h>
using namespace std;

# define int long long

int d[1000002];
int n;
void sub2(){
	
	int ans=0;
	
	pair<int,int> a[n+1];
	
	for ( int i=1; i<= n; i++){
		cin>> a[i].first>> a[i]. second;
	}
	
	sort( a+1,  a+1+n);
	
	for ( int i=2; i<= n; i++){
		if ( a[i].first> a[i-1].second){
			ans+= a[i].first- a[i-1].second  -1;
		}
	}
	
	cout<<ans<<endl;
}


void sub3(){
	int res=0;
	
	int mi= 1e9+1; int ma= -1e9-1;
	
	for ( int i=1; i<= n; i++){
		int l,r;
		cin>> l>>r;
		
		mi= min( mi, l);
		ma= max( ma, r);
		
		d[l]+=1;
		d[r+1]-=1;
	}
	
	for ( int i=mi; i<= ma; i++){
		d[i]+= d[i-1];
		if (d[i]==0){
			res+=1;
		}
	}
	cout<<res<<endl;
	
	
	
}

signed main(){
	cin>>n;
	if ( n<= 100000){
		sub2();
	}else{
		sub3();
	}
}



'''

# bài 3:
# chưa xem lại

'''     
#include<bits/stdc++.h>
using namespace std;
#define int long long

int n, q;
pair<int, int> a[100001];

int L[100001], R[100001];

int ma[100001];
signed main(){
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cin >> n >> q;
    for(int i = 1; i <= n; i++){
        cin >> a[i].first;
    }
    
    stack<int> st;
    
    for(int i = 1; i <= n;i++){ 
        while(!st.empty() && a[st.top()].first <= a[i].first) st.pop();
        
        if(st.empty()) L[i]=0;
        else L[i] = st.top();
        
        st.push(i);
    }
    
    stack<int> s;

    for (int i = 1; i <= n; i++) {
        if (s.empty()){
            s.push(i);
        }
        while (!s.empty() && a[s.top()].first < a[i].first){
            R[s.top()] = i;
            s.pop();
        }

        s.push(i);
    }

    while (!s.empty()){
        R[s.top()] = n + 1;    
        s.pop();
    }
    

    
    for(int i = 1; i <= n; i++){
        a[i].second = R[i] - L[i] - 1;
    }
    
    sort(a + 1, a + 1 + n);
    
    
    for(int i = 1; i <= n; i++){
        ma[i] = max(ma[i-1], a[i].second);
    }
    
    
    
    // cout << "\n";
    
    
    while(q--){
        int k; cin >> k;
        int l = 1, r = n; 
        int ans = 0;
        while(l <= r){
            int mid = (l + r)/2;
            if(a[mid].first <= k){
                ans = mid;
                l = mid + 1;
            }
            else{
                r = mid - 1;
            }
        }
        
        // cout << ans << " ";
        
        cout << ma[ans] << "\n";
    }
    
  
}
'''