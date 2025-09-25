# bài 1:

'''# include <bits/stdc++.h>
using namespace std;




int q;


int main(){
	cin>> q;
	
	
	vector<int> C(1000001, 1);
	
	for ( int i=2; i<= sqrt(1000001); i++){
		for ( int j=i*i;j<= 1000001; j+=i ){
			C[j]+= i;
			if ( i*i!= j){
				C[j]+= j/i;
			}
		}
	}
	
	for ( int i=1; i<= q; i++){
		int x;
		cin>> x;
		
		cout<< C[x] +x<<" ";
	}
	
	
}
'''
# bài 2:

s = input()

a = []
for i in range(len(s)):
    if s[i].isdigit(): 
        if i > 0 and s[i-1] == "-": 
            temp = "-" + s[i]
            a.append(int(temp))
        else:
            a.append(int(s[i]))



f= [0]*1000001

j=1
for i in a:
    f[j]= f[j-1]+i
    j+=1
    
for i in range(1, len(a)+ 1):
    print(f[i])
    


