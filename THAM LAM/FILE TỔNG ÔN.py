#  https://thptchuyen.ntucoder.net/Problem/Details/7022


'''  
# include <bits/stdc++.h>
using namespace std;


int n,k;
int a[2001];
int main(){
	
	
	cin>> n>>k;
	for ( int i=1 ; i<= n; i++){
		cin>> a[i];
	}
	
	
	sort(a+1,a+n+1);
	
	int res=0;
	for ( int i=n; i>=1; i-= k){
		
		res+= ( a[i]- 1)*2;
	}
	
	cout<< res;
	
}

'''

# https://thptchuyen.ntucoder.net/Problem/Details/8543

'''
def chan(n, k):
    if n < 2 * k:
        return []
    res = [2] * k
    s = 2 * k
    if (n - s) % 2 == 0:
        res[0] += n - s
    else:
        return []
    return res

def le(n, k):
    if n < k:
        return []
    res = [1] * k
    s = k
    if (n - s) % 2 == 0:
        res[0] += n - s
    else:
        return []
    return res

n, k = map(int, input().split())

if n >= k:
    if n % 2 == 0:
        x = chan(n, k)
        if x and len(x) == k:
            print("YES")
            print(' '.join(map(str, x)))
        else:
            print("NO")
    else:
        y = le(n, k)
        if y and len(y) == k:
            print("YES")
            print(' '.join(map(str, y)))
        else:
            print("NO")
else:
    print("NO")
'''





#  https://vinhdinhcoder.net/problem/contestthcsep1_a

'''
n, k = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
c = [a[i] + b[i] for i in range(n)]

c.sort(reverse=True)

sum_k = sum(c[:k])
print(sum_k/2)
 print(f"{sum_k / 2:.10f}")


'''
# https://vinhdinhcoder.net/problem/contestthcsep1_b

'''

# include <bits/stdc++.h>
using namespace std;



# define int long long


int n,p;
int a[5000001], cnt[11][11];


signed main(){
	
	ios_base::sync_with_stdio(false);
    cin.tie(NULL);
	
	cin>> n>>p;
	
	int s=0;
	bool check= false;
	
	for (int i=1; i<= n; i++){
		
		cin>> a[i];
		s+= a[i];
		
		
		int x= a[i];
		
		int k=1;
		while ( x!=0){
			if ( x%10!=9){
				check= true;	
			}
			cnt[k][ x%10]+=1;
			k+=1;
			x/= 10;
		}	
	}
	
	if ( !check){
		cout<< s- p<< endl;  // 999999-> khong chuyen	
	}else{
		
		for ( int i=10; i>= 1; i--){
			for ( int j=0; j<= 8; j++){
				
				if (p!=0  &&  p>= cnt[i][j]){
					
					s+= cnt[i][j]* ( 9-j)* pow( 10, i-1); 
					p-= cnt[i][j];
				}else{
					
					s+= p*( 9-j)* pow( 10, i-1);
					cout<< s<<endl;
					return 0;
				}
			}
		}
		cout<< s<<endl;
		
	}
	
}

'''
