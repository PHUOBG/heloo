# LÝ THUYẾT 
# S[i]= S[i-1]+ A[i]
# Tính tổng từ i->j = S[j]- S[i-1]
# C++
'''
#include<bits/stdc++.h>
using namespace std;

int n;
int a[1000];
int s[1000];

int main(){
    cin >> n;
    for(int i = 1 ; i <= n ; ++i) cin >> a[i];
    for(int i = 1 ; i <= n ; ++i){
    	s[i] = s[i - 1] + a[i];
    	cout<<s[i]<<endl;
	} 
    

    return 0;
}

'''
# Py
'''
n= int(input())
a=[ int (i ) for i in input().split()]

s=[0]*(n+1)
for i in range(0,n):
    s[i]= s[i-1]+ a[i]
    print(s[i])
'''



