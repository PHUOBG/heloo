# Lý thuyết

# Cây nhị phân là một loại ctdl, một loại tree mà mỗi NÚT ( đỉnh) sẽ quản lý một nửa đoạn



# CODE BAN SƠ


'''  
#include<bits/stdc++.h>
using namespace std;
#define int long long

int tree[4*100001];

int n, q; int a[100001];
// nút id nó sẽ quản lý 2 nút id*2, id*2 + 1
void build(int id, int l, int r){

    if(l == r){
        tree[id] = a[l];
        return;
    }

    int mid = (l + r)/2;

    build(id*2, l, mid);
    build(id*2 + 1, mid + 1, r);

    tree[id] = tree[id*2] + tree[id*2 + 1];
}

void update(int id, int l, int r, int x, int val){
    if(l > x || r < x) return;

    if(l == r && l == x){
        tree[id] = val;
        a[x] = val;
        return;
    }

    int m = (l + r)/2;

    update(id*2, l , m, x, val);
    update(id*2 + 1, m + 1, r, x, val);

    tree[id] = tree[id*2] + tree[id*2 + 1];
}

int get(int id, int l, int r, int u, int v){
    if(u > r || v < l){
        return 0;
    }

    if(u <= l && r <= v){
        return tree[id];
    }

    int mid = (l + r)/2;

    int t1 = get(id*2, l, mid, u, v);
    int t2 = get(id*2 + 1, mid + 1, r, u, v);

    return t1 + t2;
}


signed main(){
    // Tree là dạng đồ thị đặc biệt, giữa 2 đỉnh chỉ có 1 đường nối và ko có chu trình
    // Segment tree ( IT - interval tree ) là cây nhị phân mỗi đỉnh cha chứa 2 đỉnh con
    cin >> n >> q;

    build(1, 1, n);

    while(q--){
        int k; cin >> k;
        if(k == 1){
            int x,y; cin >> x >> y;
            update(1, 1, n, x, y);
        }
        else if(k == 2){
            int l, r; cin >> l >> r;
            cout << get(1,1,n,l,r) << "\n";
        }
    }
    


}'''

# Tìm tổng mảng con lớn nhất trong đoạn cho trước
'''
#include<bits/stdc++.h>
using namespace std;

const int INF = 1e9 + 1;
struct node{
    int ma, R, L, sum;
}tree[4*100001];

int n, q; int a[100001];

node Mix(node &a, node &b){
    node ans;
    ans.ma = max({a.R + b.L, a.ma, b.ma});
    ans.L = max(a.L, a.sum + b.L);
    ans.R = max(b.R, b.sum + a.R);

    ans.sum = a.sum + b.sum;

    return ans;
}


// xây dựng tree
void build(int id, int l, int r){

    if(l == r){
        // nếu l=r thì tree[id] chính bằng tại l hoặc r
        tree[id].ma = max(a[l], 0);
        tree[id].R = max(a[l], 0);
        tree[id].L = max(a[l], 0);
        tree[id].sum =  a[l];
        return;
    }

    int mid = (l + r)/2;

    build(id*2, l, mid);
    build(id*2 + 1, mid + 1, r);

    // tree[id] = tree[id*2] + tree[id*2 + 1];

    tree[id] = Mix(tree[id*2], tree[id*2 + 1]);
}

node get(int id, int l, int r, int u, int v){
    if(u > r || v < l){

        // nếu truy vấn nằm ngoài khoảng thì trả về 0( -INF)
        node x;

        x.ma = -INF;
        x.R = -INF;
        x.L = -INF;
        x.sum =  0;

        return x;
    }

    if(u <= l && r <= v){
        // nếu truy vấn có nằm trong đoạn
        return tree[id];
    }

    int mid = (l + r)/2;

    node t1 = get(id*2, l, mid, u, v);
    node t2 = get(id*2 + 1, mid + 1, r, u, v);
    
    node t = Mix(t1, t2);

    return t;
}


signed main(){
    // Tree là dạng đồ thị đặc biệt, giữa 2 đỉnh chỉ có 1 đường nối và ko có chu trình
    // Segment tree ( IT - interval tree ) là cây nhị phân mỗi đỉnh cha chứa 2 đỉnh con
    cin >> n;
    for(int i = 1; i <= n; i++){
        cin >> a[i];
    }

    build(1, 1, n);

    cout << get(1,1,n,2,5).ma << "\n";

}
'''


#  https://oj.vnoi.info/contest/segtree/all



# bài 1:


'''  
#include <bits/stdc++.h>
using namespace std;

#define int long long
const int MAXN = 1000005;
int tree[4 * MAXN];
int a[MAXN];
int n, q;
// tại 1 nút id nó sẽ quản lý 2 nút id*2 và id*2+1

void build(int id, int l, int r) {
    if (l == r) {
          // lúc này đã đi đến cuối cây
        tree[id] = a[l];// thì tại vị trí id tree của nó bằng chính nó là l hoặc r
        return;// return đã build xong
    }
    int mid = (l + r) / 2;
    build(id * 2, l, mid);
    build(id * 2 + 1, mid + 1, r);
    tree[id] = max(tree[id * 2], tree[id * 2 + 1]);
}

void update(int id, int l, int r, int x, int val) {
    if (l > x || r < x) {
        return;
    }
    if (l == r && l == x) {
        tree[id] = val;
        a[x] = val;// tại x đổi giá trị thành val 
        return;
    }
    int mid = (l + r) / 2;
    update(id * 2, l, mid, x, val);
    update(id * 2 + 1, mid + 1, r, x, val);
    tree[id] = max(tree[id * 2], tree[id * 2 + 1]);
}

int get(int id, int l, int r, int u, int v) {
    if (u > r || v < l) {
        return 0;
    }
    if (u <= l && r <= v) {
        return tree[id];
    }
    int mid = (l + r) / 2;
    int t1 = get(id * 2, l, mid, u, v);
    int t2 = get(id * 2 + 1, mid + 1, r, u, v);
    return max(t1, t2);
}

signed main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }
    cin >> q;
    build(1, 1, n);

    for (int i = 1; i <= q; i++) {
        int k;
        cin >> k;
        if (k == 1) {
            int x, y;
            cin >> x >> y;
            update(1, 1, n, x, y);
        } else {
            int l, r;
            cin >> l >> r;
            cout << get(1, 1, n, l, r) << endl;
        }
    }

    return 0;
}
'''

# bài 2:
'''
#include <bits/stdc++.h>
using namespace std;

#define int long long
const int MAXN = 1000005;
int tree[4 * MAXN];
int a[MAXN];
int n, q;
// t?i 1 nút id nó s? qu?n lý 2 nút id*2 và id*2+1

void build(int id, int l, int r) {
    if (l == r) {
          // lúc này dã di d?n cu?i cây
        tree[id] = a[l];// thì t?i v? trí id tree c?a nó b?ng chính nó là l ho?c r
        return;// return dã build xong
    }
    int mid = (l + r) / 2;
    build(id * 2, l, mid);
    build(id * 2 + 1, mid + 1, r);
    tree[id] = tree[id * 2]+ tree[id * 2 + 1];
}

void update(int id, int l, int r, int x, int val) {
    if (l > x || r < x) {
        return;
    }
    if (l == r && l == x) {
        tree[id] = val;
        a[x] = val;// t?i x d?i giá tr? thành val 
        return;
    }
    int mid = (l + r) / 2;
    update(id * 2, l, mid, x, val);
    update(id * 2 + 1, mid + 1, r, x, val);
    tree[id] = tree[id * 2]+ tree[id * 2 + 1];
}

int get(int id, int l, int r, int u, int v) {
    if (u > r || v < l) {
        return 0;
    }
    if (u <= l && r <= v) {
        return tree[id];
    }
    int mid = (l + r) / 2;
    int t1 = get(id * 2, l, mid, u, v);
    int t2 = get(id * 2 + 1, mid + 1, r, u, v);
    return t1+ t2;
}

signed main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    cin >> n;
    cin >> q;
    build(1, 1, n);

    for (int i = 1; i <= q; i++) {
        int k;
        cin >> k;
        if (k == 1) {
            int x, y;
            cin >> x >> y;
            update(1, 1, n, x, y);
        } else {
            int l, r;
            cin >> l >> r;
            cout << get(1, 1, n, l, r) << endl;
        }
    }

    return 0;
}
'''


#  bài 3:
'''
#include<bits/stdc++.h>
using namespace std;

#define int long long

const int INF = 1e17 + 1;

int tree[4*100001]; 
int lazy[4*100001];

int n, q; 
int a[100001];

void Lazy(int id){
    if(lazy[id]){
        tree[id*2] += lazy[id];
        tree[id*2 + 1] += lazy[id];

        lazy[id*2] += lazy[id];
        lazy[id*2 + 1] += lazy[id];

        lazy[id] = 0;
    }
}

void build(int id, int l, int r){
    if(l == r){
        tree[id] = a[l];
        return;
    }

    int mid = (l + r)/2;

    build(id*2, l, mid);
    build(id*2 + 1, mid + 1, r);

    tree[id] = max(tree[id*2], tree[id*2 + 1]);
}

void update(int id, int l, int r, int u, int v, int x){
    if(v < l || r < u) return;

    if(u <= l && v >= r){
        tree[id] += x;
        lazy[id] += x;
        return;
    }

    int mid = (l + r)/2;

    Lazy(id);  // đẩy cộng giá trị val xuống 2 cái phía dưới

    update(id*2, l , mid, u, v, x);
    update(id*2 + 1, mid + 1, r, u, v, x);

    tree[id] = max(tree[id*2], tree[id*2 + 1]);
}

int get(int id, int l, int r, int u, int v){
    if(v < l || r < u) return -INF;

    if(u <= l && r <= v){
        return tree[id];
    }

    int mid = (l + r)/2;

    Lazy(id);

    int t1 = get(id * 2, l, mid, u, v);
    int t2 = get(id * 2 + 1, mid + 1, r, u, v);

    return max(t1, t2);
}

signed main(){
    cin >> n;
    for(int i = 1; i <= n; i++){
        cin >> a[i];
    }
    cin >> q;
    build(1, 1, n); 

    while(q--){
        int k; 
        cin >> k;
        if(k == 1){
            int x, y, val;
            cin >> x >> y >> val;
            update(1, 1, n, x, y, val); 
        }
        else{
            int l, r;
            cin >> l >> r;
            cout << get(1, 1, n, l, r) << "\n"; 
        }
    }
}

'''   


# bài 4:
'''
#include <bits/stdc++.h>
using namespace std;

#define int long long

const int INF = 1e18;
int a[100001];
int n, k;
int tree[4 * 100001];
int dp[100001];

void build(int id, int l, int r) {
    if (l == r) {
        tree[id] = dp[l]; 
        return;
    }

    int mid = (l + r) / 2;
    build(id * 2, l, mid);
    build(id * 2 + 1, mid + 1, r);

    tree[id] = max(tree[id * 2], tree[id * 2 + 1]);
}

void update(int id, int l, int r, int x, int val) {
    if (l == r) {
        tree[id] = val;
        return;
    }

    int mid = (l + r) / 2;
    if (x <= mid) {
        update(id * 2, l, mid, x, val);
    } else {
        update(id * 2 + 1, mid + 1, r, x, val);
    }

    tree[id] = max(tree[id * 2], tree[id * 2 + 1]);
}

int get(int id, int l, int r, int u, int v) {
    if (u > r || v < l) {
        return -INF;  
    }

    if (u <= l && v >= r) {
        return tree[id];
    }

    int mid = (l + r) / 2;
    int t1 = get(id * 2, l, mid, u, v);
    int t2 = get(id * 2 + 1, mid + 1, r, u, v);

    return max(t1, t2);
}

signed main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    cin >> n >> k;

    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    for (int i = 1; i <= n; i++) {
        dp[i] = -INF;
    }

    dp[n] = a[n];
    build(1, 1, n);

    for (int i = n - 1; i >= 1; i--) {
        dp[i] = a[i];
        if (i + 1 <= n) {
            int max_val = get(1, 1, n, i + 1, min(i + k, n));
            dp[i] += max(max_val,(int) 0); 
        }

        update(1, 1, n, i, dp[i]);
    }

    int result = *max_element(dp + 1, dp + n + 1);
    cout << result << endl;

    return 0;
}
'''


# 