# N NHỎ <= 40 VÀ M CỰC LỚN; Vi VÀ Wi KHÔNG QUAN TRỌNG

# Lý thuyết

# Đây là một dạng balo: với giới hạn như sau: N cực lớn ( 1<= N <= 40 )
# W và V cực lớn 1<= W <= 10^9; 1<= V <= 10^9



# Kỹ thuật MITM được mô tả như sau:

# Chia  phần tử thành  tập: Gồm (1-> n/2) và ( n/2-> n)
# Quay lui ở tập (1-> n/2) và lưu tổng của tất cả tập con vào mảng (tập con: 1,2,3-> 1,2; 1,3;...).
# Tương tự, quay lui ở tập ( n/2-> n).
#       -> Kích thước tối đa của mỗi tập là 2^k( với k=n/2) (cứ mỗi phần tử có 2 lựa chọn: chọn hoặc ko chọn)
# Bây giờ, ta cần kết hợp 2 mảng lại:
# Để tối ưu, ta sắp xếp mảng ( n/2-> n) trước.
# Sau đó, lặp qua từng phần tử của (1-> n/2), với mỗi phần tử,
# ta tìm kết quả phù hợp nhất bằng cách tìm kiếm nhị phân phần tử ở mảng (1-> n/2)
# trong mảng ( n/2-> n) 



# CODE Ban Sơ

'''
# include <bits/stdc++.h>
using namespace std;

// M: giá tri cao nhât mà cân nang không vuot quá M
int n, M;
int w[41], v[41];

int sumVA[2000001];
int sumWA[2000001];
int sumVB[2000001];
int sumWB[2000001];

int cntA;
int cntB;
// bns
pair<int, int> B[2000001];
int maxVB[2000001];

int ma;// res

void TryA(int i, int tongv, int tongw){
    if(tongw > M){
        return;
    }

    if(i > n/2){
        cntA++;
        sumWA[cntA] = tongw;
        sumVA[cntA] = tongv;
        return;
    }

    TryA(i+1, tongv, tongw);
    TryA(i+1, tongv + v[i], tongw + w[i]);
}


void TryB( int i, int tongv, int tongw){
	if (tongw>M){
		return;
	}
	if (i>n){
		cntB++;
		B[cntB].first= tongw;
		B[cntB].second= tongv;
		return;
	}
	TryB( i+1, tongv, tongw);
	TryB(i+1, tongv+ v[i], tongw+ w[i]);
}

int main(){
	cin>>n>>M;
	
	for (int i=1; i<=n; i++){
		cin>> w[i]>> v[i];
	}
	// xu ly 2 phan mang
	TryA(1,0,0);
	TryB(n/2 +1,0,0);
	// bns
	sort(B+1, B+ cntB+1);
	
	for (int i=1;i<= cntB; i++){
		sumWB[i]=B[i].first; // lay w cua B cho vao sumWB
		maxVB[i]= max(maxVB[i-1], B[i].second); // lay max v dê bns
	}
	
	for (int i=1; i<= cntA; i++){
		int j= upper_bound( sumWB+1, sumWB+1+cntB, M- sumWA[i])- sumWB-1;
		// tim vi tri sumWB[i] dau tien sao cho sumWB[i] + sumWA[i]> M
		// -sumWB de lay vi tri trong mang sumWB vì upper_bound chi tra ve con tro nên
		// phai -sumWB moi ra phan tu thu i nao do
		//  upper này nó lay thg dau tien lon hon nên -1 de lay thg dau tien < =
		
		ma= max( ma, sumVA[i]+  maxVB[j]);
	}
	cout<<ma<<endl;
}

'''



# Bài tập:

# Có N cục vàng, mỗi cục vàng có trọng lượng Wi và giá trị Vi . Bạn có một cái túi có tải trọng tối đa là M .
# Hỏi tổng giá trị vàng lớn nhất có thể thu được mà không làm rách túi.


# Cho mảng a gồm n số nguyên, đếm số lượng dãy con tăng có độ dài 3 .
# Giới hạn:
# 1<= n<=200
# 1<=ai<=10^9
'''
# include <bits/stdc++.h>
using namespace std;

int n;
int a[2001];
int res=0;
int main(){
	cin>>n;
	for (int i=1; i<= n; i++){
		cin>>a[i];
	}
	
// bắt đầu từ j:  tìm a[i]<a[j] trong đoạn từ 1-> j
// tìm tiếp a[j]< a[k] trong đoạn j-> n
	for (int j=1; j<=n; j++){
		int dem1=0, dem2=0;
		for (int i=1; i<=j; i++){
			if (a[i]< a[j]){
				dem1+=1;
			}
		}
		for ( int k= j; k<=n;k++ ){
			if (a[k]> a[j]){
				dem2+=1;
			}
		}
		res+= dem1*dem2; 
	}
	cout<<res<<endl;
	

}'''


# Cho mảng a gồm n số nguyên và số nguyên x.
# Ta cần tìm 4 vị trí phân biệt sao cho tổng giá trị ở 4 vị trí đó bằng x.

# Giới hạn:
# 1<= n<=1000
# 1<= x, ai<= 10^9




'''    
# include <bits/stdc++.h>
using namespace std;

int n, x;
int a[1005];


int main(){
	cin>>n>>x;
	
	for (int i=1;i<= n; i++){
		cin>>a[i];
	}
	
	map< int, pair<int,int> > mp;
// ai+aj+ak+al=x => ak+al= x- ai-aj


// tìm các cặp a[k]+ a[l]
	for (int i=1; i<=n; i++){
		for (int j=i+1; j<=n; j++){
			mp[a[i]+ a[j]]= make_pair(i,j);
		}
	}
 
// tìm x- a[i]- a[j], nếu có ak+al= x- ai-aj thỏa mãn thì in cả k và l
	for (int i=1; i<= n; i++){
		for (int j=i+1; j<=n; j++){
			int X= x- a[i]- a[j];
			if ( mp.count(X)) {
				pair< int,int> ar= mp[X];
				if ( j<ar.first){  // nếu k >j thì ok in ra
					cout<<i<<j<<ar.first<<ar.second<<endl;
					return 0;
				}
			}
		}
	}
}
'''




 


