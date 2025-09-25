
####################################################### ĐỒ THỊ 1 ########################################################
# bài 1:  Phụ Trách Học Tập
'''# include <bits/stdc++.h>
using namespace std;

int n,k;
vector< int> adj[10000001];
bool visited[10000001];
int tplt;

void DFS(int u){
	visited[u]= true;
	for (int v: adj[u]){
		if (visited[v]== false){
			DFS(v);
		}
	}
}

int main(){
	
	cin>>n>>k;
	
	for (int i=1; i<= k; i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	for (int i=1; i<=n; i++){
		if (visited[i]==false){
			DFS(i);
			tplt+=1;
		}
	}
	cout<<tplt<<endl;
}
'''

# Nhóm bạn nhỏ
'''
# include <bits/stdc++.h>
using namespace std;

int n,k;
vector< int> adj[10000001];
bool visited[10000001];
int ma=-1000000000;

int DFS(int u){
	visited[u]= true;
	int kaka=1;
	for (int v: adj[u]){
		if (visited[v]== false){
			kaka+=DFS(v);
		}
	}
	return kaka;
}

int main(){
	
	cin>>n>>k;
	
	for (int i=1; i<= k; i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	for (int i=1; i<=n; i++){
		if (visited[i]==false){
			ma= max(ma,DFS(i) );
		}
	}
	cout<<ma<<endl;
	
}
'''

# Xây Dựng đường đi
'''
# include <bits/stdc++.h>
using namespace std;

vector <int> adj[1001];
bool visited[1001];
int n,m,cnt;
vector<int> a;
void BFS(int u){
	queue<int> q;
	visited[u]= true;
	
	q.push(u);
	while (!q.empty()){ 
		int u= q.front();
		q.pop();
		for (int v: adj[u]){
			if (visited[v]== false){
				q.push(v);
				visited[v]= true;
			}
		}
	}
}

int main(){
	
	cin>>n>>m;
	
	for (int i=1; i<= m; i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	int dem=0;
	for (int i=1; i<=n; i++){
		if (visited[i]==false){
			dem+=1;
			a.push_back(i);
			BFS(i);
			cnt++;
		}
	}
	cout<<dem-1<<endl;
	for (int i=1; i<= dem-1;i++){
		cout<<a[i-1]<<' '<<a[i]<<endl;
	}

}
'''
# Con Bò Ngu

'''#include <bits/stdc++.h>
using namespace std;

vector<int> adj[1000001];
bool visited[1000001];
int n, m;
vector<int> huhu;

void BFS(int u) {
    queue<int> q;
    visited[u] = true;
    q.push(u);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        huhu.push_back(u);
        for (int v : adj[u]) {
            if (!visited[v]) {
                q.push(v);
                visited[v] = true;
            }
        }
    }
}

int main() {
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cin >> n >> m;

    for (int i = 1; i <= m; i++) {
        int x, y;
        cin >> x >> y;
        adj[x].push_back(y);
        adj[y].push_back(x);
    }

    BFS(1);

    vector<int> kaka;
    for (int i = 1; i <= n; i++) {
        if (!visited[i]) {
            kaka.push_back(i);
        }
    }
    if (kaka.empty()) {
        cout << 0 << endl;
    } else {
        sort(kaka.begin(), kaka.end());
        for (int i : kaka) {
            cout << i << endl;
        }
    }

    return 0;
}


'''

# bài cúi: học học 10A1
'''
#include <bits/stdc++.h>
using namespace std;

vector<int> adj[1000001];
bool visited[1000001];
int n, m;

int tim_max(const vector<int>& tv) {
    int ma = -1, l = -1;
    for (int v : tv) {
        int i = adj[v].size();
        if (i > ma || (i == ma && v < l)) {
            ma = i;
            l = v;
        }
    }
    return l;
}

vector<int> BFS(int u) {
    vector<int> tv;
    queue<int> q;
    visited[u] = true;
    q.push(u);

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        tv.push_back(u);

        for (int v : adj[u]) {
            if (!visited[v]) {
                q.push(v);
                visited[v] = true;
            }
        }
    }

    return tv;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    cin >> n >> m;

    memset(visited, false, sizeof(visited));

    for (int i = 0; i < m; i++) {
        int x, y;
        cin >> x >> y;
        adj[x].push_back(y);
        adj[y].push_back(x);
    }

    vector<int> kaka;

    for (int i = 1; i <= n; i++) {
        if (!visited[i]) {
            vector<int> tv = BFS(i);
            int res = tim_max(tv);
            kaka.push_back(res);
        }
    }

    sort(kaka.begin(), kaka.end());

    for (int v : kaka) {
        cout << v << " ";
    }
    cout << endl;

    return 0;
}
'''
'''
10 7
4 3
4 1
8 5
8 6
4 2
8 2
7 9
'''
################################################################## ĐỒ THỊ 2 ##################################################################


# HAI BÀI DFS THUẦN TÚY
# Bài tiếng anhhhhh

'''
// tuong tu bai Chuy?n bay kh? h?i 2


#include <bits/stdc++.h>
using namespace std;


int n,m,k;
int s,e;
vector<int> adj[1001];
int parent[1001];
bool visited[1001];


bool DFS( int u){
	
	visited[u]= true;
	for ( int v: adj[u]){
		if (!visited[v]){
			parent[v]= u;
			if (DFS(v)){
				return true;
			}
		} else if( v!= parent[u]){
			s=v; e=u;
			stack<int> cycle;
			cycle. push(s);
			while ( e!=s){
				cycle.push(e);
				e=parent[e];
			}
			
			if ( (int) cycle.size()>k){
				cout<<cycle.size()<<endl;
				cout<< s<<" ";
				while (!cycle.empty()){
					if (cycle.top()!= s){
						cout<<cycle.top()<<' ';
					}
					cycle.pop();
				}
			}
			
			return true;
		}
	}
	return false;
}

int main(){
	cin>>n>>m>>k;
	for (int i=1;i<= m; i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	for (int i=1;i<= n; i++){
		if (! visited[i]){
			if (DFS(i)){
				return 0;
			}
		}
	}
}
'''

# Chuyến bay khứ hồi
'''
# include <bits/stdc++.h>
using namespace std;
vector<int> adj[1001];
int color[1001];
int n,m;

bool DFS(int u){
	color[u]= 1;
	for (int v: adj[u]){
		if (color[v]==0){
			if (DFS(v)){
				return true;
			}
		}else if ( color[v]==1){
			return true;
		}
	}
	color[u]= 2;
	return false;
}
int main(){
	cin>>n>>m;
	for (int i=1; i<=m; i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y);
	}
	memset(color, 0, sizeof(color)); 
	for (int i=1; i<= n; i++){
		if(color[i]==0){
			if (DFS(i)){
				cout<<"YES"<<endl;
				return 0;
			}
		}
	}
	cout<<"NO"<<endl;
}
'''

# Chuyến bay khứ hồi 2
 
 
# in dấu chân của chu trình, ví dụ 1-> 2-> 3 ( 1-2, 2-3, 3-1)
# nếu xác định tại đỉnh 1 có có chu trình : gọi parent từ từ về 1


# Cách biến tấu kiểm tra chu trình gọi là DFS thuần túy



'''


// in ra dau chan cua chu trinh


# include <bits/stdc++.h>
using namespace std;

int n,m,s,e;

vector<int> adj[10001];
int color[1001];
int parent[1001];

bool DFS( int u){
	color[u]= 1;// dang tham
	for (int v: adj[u]){
		if( color[v]==0){  // neu chua duoc tham-> ko phai chu trinh
			parent[v]= u;
			if ( DFS(v)){
				return true;
			}
		} else if(  color[v]==1 && v!= parent[u]){ // quay DFS(v) cho den khi ve lai dinh ban dau =1
			s=v; e=u;  
			stack<int> cycle;
			cycle.push(s);
			
			// quay lui tim bo: 1->3->2-> 1
			while ( e!=s){
				cycle.push(e);
				e= parent[e];
			}
			
			cout<< cycle.size() +1<< endl;
			cout<< v<<' ';
			// in ket qua dau chan
			while (!cycle.empty()){
				cout<<cycle.top()<<' ';
				cycle.pop();
			}
		}
	}
	color[u]=2; // da tham xong
	return false;

}



int main(){
	cin>>n>>m;
	for (int i=1; i<= m; i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y); // do thi co huong
	}
	
	for (int i=1; i<= n; i++){
		sort(adj[i].begin(), adj[i]. end());
	}
	
	for (int i=1; i<= n; i++){
		if (color[i]==0){
			if (DFS(i)){  // cho in ra lun, xong thi return 0
				return 0;
			}
		}
	}
}
'''
#***************************


# LỚN HƠN NHỎ HƠN


''' 

# include <bits/stdc++.h> 
using namespace std;

int n,m;
map<string, int> degree;
map<string, vector<string>> adj;
set<string> kaka;

void Kahn(){
	queue<string> q;
	for (const auto &i : kaka){
		if (degree[i]==0){
			q.push(i);
		}
	}
	
	vector<string> topo;
	while (!q.empty()){
		string u= q.front();
		q.pop();
		topo.push_back(u);
		for (string v: adj[u]){
			degree[v]-=1;
			if (degree[v]==0){
				q.push(v);
			}
		}
	}
	
	
	if (topo.size() <n){
		cout<<"NO"<<endl;
	}else{
		cout<<"YES"<<endl;
	}
	
	
}


int main(){
	cin>>n>>m;
	
	
	for (int i=1; i<= m; i++){
		string x,y;
		cin>>x>>y;
		adj[x].push_back(y);
		degree[y]+=1;
		kaka.insert(x);
		kaka.insert(y);
		
	}
	Kahn();
}
'''


# Nhiệm vụ của bạn

#  in ra bất kỳ giải pháp hợp lệ

'''
#include <bits/stdc++.h>
using namespace std;

int n,m,s,e;
vector<int> adj[1001];
int color[1001];
int parent[1001];

bool DFS( int u){
	color[u]=1;
	for (int v: adj[u]){
		if ( color[v]==0){
			parent[v]=u;
			if (DFS(v)){
				return true;
			}
		}else if( color[v]==1 && v!= parent[u]){
			s=v; e=u;
			stack<int> cycle;
			cycle. push(s);
			
			while (e!=s){
				cycle.push(e);
				e=parent[e];
			}
			
			cout<<v<<" ";
			while (!cycle.empty()){
				cout<<cycle.top()<<" ";
				cycle.pop();
			}
		}
	}
	color[u]=2;
	return false;
}


int main(){
	cin>>n>>m;
	for (int i=1; i<= m; i++){
		int x,y;
		cin>> x>>y;
		adj[x].push_back(y);
	
	}
	
	for (int i=1; i<= n; i++){
		sort( adj[i].begin(), adj[i].end());
	}
	
	for (int i=1; i<= n;i++){
		if (color[i]==0){
			if ( DFS(i)){
				return 0;
			}
		}
	}
}
'''

# BYTELAND tương tự
'''  
# include <bits/stdc++.h>
using namespace std;

int n,m,s,e;

vector<int> adj[10001];
int color[1001];
int parent[1001];

bool DFS( int u){
	color[u]= 1;// dang tham
	for (int v: adj[u]){
		if( color[v]==0){  // neu chua duoc tham-> ko phai chu trinh
			parent[v]= u;
			if ( DFS(v)){
				return true;
			}
		} else if(  color[v]==1 && v!= parent[u]){ // quay DFS(v) cho den khi ve lai dinh ban dau =1
			s=v; e=u;  
			stack<int> cycle;
			cycle.push(s);
			
			// quay lui tim bo: 1->3->2-> 1
			while ( e!=s){
				cycle.push(e);
				e= parent[e];
			}
			
			cout<< cycle.size() +1<< endl;
			cout<< v<<' ';
			// in ket qua dau chan
			while (!cycle.empty()){
				cout<<cycle.top()<<' ';
				cycle.pop();
			}
		}
	}
	color[u]=2; // da tham xong
	return false;

}



int main(){
	cin>>n>>m;
	for (int i=1; i<= m; i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y); // do thi co huong
	}
	
	for (int i=1; i<= n; i++){
		sort(adj[i].begin(), adj[i]. end());
	}
	
	for (int i=1; i<= n; i++){
		if (color[i]==0){
			if (DFS(i)){  // cho in ra lun, xong thi return 0
				return 0;
			}
		}
	}
	
}
'''

#################################################################################################################################################################
# Bảo vệ trước Hacker


# kiểm tra có liên thông ko
'''  

# include <bits/stdc++.h>
using namespace std;

int m,n;
vector<int> adj[1001];
int visited[1001];
int tplt=0 ;


void DFS( int u){
	visited[u]= true;
	for ( int v: adj[u]){
		if (visited[v]== false){
			DFS(v);
		}
	}
}

int main(){
	cin>>n>>m;
	for (int i=1; i<= m; i++ ){
		int x,y;
		cin>> x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	for (int i=1 ; i<= n; i++){
		if (visited[i]== false){
			DFS(i);
			tplt+=1;
		}
	}
	if (tplt==1){
		cout<<"YES"<<endl;
	}else{
		cout<<"NO"<<endl;
	}
	
}
'''

#  Mạng máy tính


'''   
# include <bits/stdc++.h>
using namespace std;

int m,n;
vector<int> adj[1001];
int visited[1001];
int tplt=0 ;


void DFS( int u){
	visited[u]= true;
	for ( int v: adj[u]){
		if (visited[v]== false){
			DFS(v);
		}
	}
}

int main(){
	cin>>n>>m;
	for (int i=1; i<= m; i++ ){
		int x,y;
		cin>> x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	for (int i=1 ; i<= n; i++){
		if (visited[i]== false){
			DFS(i);
			tplt+=1;
		}
	}
	cout<< tplt-1<<endl;
	
}
''' 


# chi phí xây dựng mạng MO
'''   
# include <bits/stdc++.h>

using namespace std;

int n,m;

int d;
vector<pair<int,int>> temp;


vector<pair<int, int>> adj[1001];
bool taken[1001];

void Prim( int s){
   	priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int,int>>> pq;
	taken[s]= true;
	
	
	// cho tat ca cac canh ke vao pq
	for ( auto x: adj[s]){
		if (!taken[x.first]){
			pq.push({ x.second, x.first});
		}
	}
	// lay cac canh co w nho tu pq
	while ( !pq.empty()){
		pair<int, int> top= pq.top();
		pq.pop();
		
		int u= top.second; int w= top.first;
		
		if (!taken[u]){
			taken[u]= true;
			d+=w;
			for ( auto x: adj[u]){
				if (!taken[x.first]){
					pq.push({x.second, x. first});
				}
			}
		}
	}
	cout << d << endl;
    
}


int main(){
	cin>>n;
	
	temp.resize(n+1);
	for ( int i=1 ; i<= n; i++){
		cin>> temp[i].first >> temp[i].second;
	}
	
	for ( int i=1; i<= n; i++){
		for ( int j=i; j<= n; j++){
			int w= ( temp[i].first  -temp[j].first )* ( temp[i].first  -temp[j].first )+ (( temp[i].second  -temp[j].second )*( temp[i].second  -temp[j].second ));
			
			
			adj[i].push_back({j,w});
			adj[j].push_back({i,w});
		}
	}
	
	
	Prim(1);
    return 0;
}
''' 

#   có n thành phố và m đường giữa họ

'''   
#include <bits/stdc++.h>
using namespace std;

// O(V + E) - d? ph?c t?p không gian
int n, m;
int parent[1001];
int siz[1001];

// Kruskal
int d = 0; // Kh?i t?o bi?n d d? luu t?ng tr?ng s?
struct edge {
    int x, y, w;
};

vector<edge> e; // Kh?i t?o vector d? luu các c?nh

// Hàm Find v?i path compression
int Find(int u) {
    if (u == parent[u]) {
        return u;
    } else {
        return parent[u] = Find(parent[u]);
    }
}

// Hàm Union v?i union by size
bool Union(int u, int v) {
    int x = Find(u);
    int y = Find(v);

    if (x == y) return false;

    if (siz[x] >= siz[y]) {
        siz[x] += siz[y];
        parent[y] = x;
    } else {
        siz[y] += siz[x];
        parent[x] = y;
    }

    return true;
}

void Kruskal() {
    // S?p x?p các c?nh theo tr?ng s? tang d?n
    vector<edge> save;
    sort(e.begin(), e.end(), [](edge x, edge y) -> bool {
        return x.w < y.w;
    });

    for (auto k : e) {
        if (save.size() == n - 1) break;    // N?u dã d? n-1 c?nh

        if (Union(k.x, k.y)) {  // N?u thêm c?nh k vào thì không t?o chu trình
            save.push_back(k);
            d += k.w;
        }
    }

    cout << d << "\n";
//    for (auto E : save) {
//        cout << E.x << " " << E.y << " " << E.w << "\n";
//    }
}

int main() {
    cin >> n >> m;
    e.resize(m); // Kh?i t?o kích thu?c cho vector e

    for (int i = 1; i <= n; i++) {
        parent[i] = i;
        siz[i] = 1;
    }

    for (int i = 0; i < m; i++) {
        cin >> e[i].x >> e[i].y >> e[i].w;
    }

    Kruskal();

    return 0;
}
'''  

# Chi phí đường đi
'''  
#include <bits/stdc++.h>
using namespace std;

// O(V + E) - d? ph?c t?p không gian
int n, m;
int parent[1001];
int siz[1001];

// Kruskal
int d = 0; // Kh?i t?o bi?n d d? luu t?ng tr?ng s?
struct edge {
    int x, y, w;
};

vector<edge> e; // Kh?i t?o vector d? luu các c?nh

// Hàm Find v?i path compression
int Find(int u) {
    if (u == parent[u]) {
        return u;
    } else {
        return parent[u] = Find(parent[u]);
    }
}

// Hàm Union v?i union by size
bool Union(int u, int v) {
    int x = Find(u);
    int y = Find(v);

    if (x == y) return false;

    if (siz[x] >= siz[y]) {
        siz[x] += siz[y];
        parent[y] = x;
    } else {
        siz[y] += siz[x];
        parent[x] = y;
    }

    return true;
}

void Kruskal() {
    // S?p x?p các c?nh theo tr?ng s? tang d?n
    vector<edge> save;
    sort(e.begin(), e.end(), [](edge x, edge y) -> bool {
        return x.w < y.w;
    });

    for (auto k : e) {
        if (save.size() == n - 1) break;    // N?u dã d? n-1 c?nh

        if (Union(k.x, k.y)) {  // N?u thêm c?nh k vào thì không t?o chu trình
            save.push_back(k);
            d += k.w;
        }
    }

    int x= save.size();
    cout<<save[x-1].w<<endl;
}

int main() {
    cin >> n >> m;
    e.resize(m); // Kh?i t?o kích thu?c cho vector e

    for (int i = 1; i <= n; i++) {
        parent[i] = i;
        siz[i] = 1;
    }

    for (int i = 0; i < m; i++) {
        cin >> e[i].x >> e[i].y >> e[i].w;
    }

    Kruskal();

    return 0;
}

''' 

#  https://cses.fi/problemset/task/1693
'''

#include<bits/stdc++.h>
using namespace std;

set<int> adj[100001];
int in[100001], out[100001];

int n,m;

int u, v, cnt = 0;

int node1, node2;

void Euler(int u){
    stack<int> s;
    vector<int> tmp;

    s.push(u);

    while(!s.empty()){
        int x = s.top();

        if(adj[x].size() != 0){
            int y = *adj[x].begin();
            s.push(y);

            adj[x].erase(y);
        }
        else{
            s.pop();
            tmp.push_back(x);
        }    
    }
    
    if((int) tmp.size() != (m + 1)){
        cout << "IMPOSSIBLE" << "\n";
        return;
    }
    
    
    reverse(tmp.begin() , tmp.end());
    
    for(int x : tmp){
        cout << x << " ";
    }

    
}


int main(){

    cin >> n >> m;

    for(int i = 1; i <= m; i++){
        int x,y; cin >> x >> y;
        adj[x].insert(y);
        out[x]++; in[y]++;
    }
    
    for(int i = 1; i <= n; i++){
        if(in[i] == out[i]){
            cnt++;
        }
        if(in[i] - out[i] == 1){
            v++;
            node2 = i;
        }
        
        if(out[i] - in[i] == 1){
            u++;
            node1 = i;
        }
    }
    if(node2 != n || node1 != 1){
 
        cout << "IMPOSSIBLE" << "\n";
        return 0;
    }
    
    if(!(cnt == n - 2 && u == 1 && v == 1)){

        cout << "IMPOSSIBLE" << "\n";
        return 0;
    }
    
    
    Euler(1);

}'''

