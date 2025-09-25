################ CÁC VẤN ĐỀ LIÊN QUAN ĐẾN XÂU ĐỐI XỨNG #################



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


# tìm xâu con đối xứng dài nhất



'''

# include <bits/stdc++.h>
using namespace std;


string s;
bool f[1001][1001];


int main(){
	cin>> s;
	int n= s.size();
	
	memset( f, false, sizeof(f));
	// tai ( i-> i)
	for ( int i=0; i< n; i++){
		f[i][i]= true;
	}
	
	
	// tai ( i-> i+1 )
	for ( int i=0; i<n; i++){
		if ( s[i]== s[i+1]){
			f[i][i+1]= true;
		}
	}
	for ( int k=2; k<n; k++){   // khoang cach tu ( i-> j)
		for ( int i=0; i< n-k; i++){
			int j= i+k;
			f[i][j]= f[i+1][ j-1] && ( s[i]== s[j]);  // true && true
		}
	}
	
	
	int res=0;
	
	for ( int i=0; i<n; i++){
		for ( int j=0; j<n; j++){
			if ( f[i][j]){  // tra ve true
				res= max( res, j-i+1);
			}
		}
	}
	
	cout<< res<<endl;
	
	return 0;
}
'''

# số lần cắt để chia sâu s thành xâu đối xứng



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
    
    fill(f, f + n + 1, 1e8);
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


# số từ cần thêm để thành xâu đối xứng


'''
# include <bits/stdc++.h>
using namespace std;


string s;

int f[1001][1001];

int main(){
	
	cin>> s;
	
	int n= s.size();
	
	// i-> i
	
	for ( int i=0; i<n; i++){
		f[i][i]= 0;
	}
	
	for ( int k=2; k<= n; k++){
		for ( int i=0; i<= n -k ;i++ ){ // <=
			int j=i+k-1;
			
			if ( s[i]== s[j]){
				f[i][j]= f[i+1][j-1]; 
			}else{
				f[i][j]= min( f[i+1][j], f[i][j-1] ) + 1 ;
			}
		}
	}
	
	cout<<  f[0][ n-1]<< endl;
	
}
'''



################################ Các hàm có sẵn trong c++ #########################################


'''
+   push_back()

+   pop_back()

+   append()
-> append 1 chuỗi từ đoạn i-> j
vd:
    s.append(t, 1, 5);

+    insert()

vd:
    s.insert(0, "blog ");
    
    
+  erase() : xóa x ký tự từ vị trí y

vd :  t.erase(2, 4);

+ s.substr(pos) : Trả về xâu con của xâu s tính từ chỉ số pos
s.substr(pos, n) : Trả về xâu con gồm n ký tự tính từ chỉ số pos của xâu s

+ s.find("28tech")  -> nếu tìm thấy trả về vị trí đầu tiên trong xâu tìm thấy, ko thấy trả về string::npos 
'''

#int num = stoi(str);


#stoi-> " "


########################################## Các hàm có sẵn trong python #####################################



'''

1.  string.count(sub, start, end)


2. string.find(str, start, end)  -> nếu tìm thấy trả về vị trí đầu tiên, không thấy trả về -1


3. chữ:   isalpha()

   số:   isdigit()
    

4.  string.join(squence)


'''


