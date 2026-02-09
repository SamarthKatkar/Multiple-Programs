#include<iostream>
using namespace std;
int main()
{
    int a,b,temp;
    cout<<"Enter 1st number:";
    cin>>a;
    cout<<"Enter 2nd number:";
    cin>>b;
    temp=a;
    a=b;
    b=temp;
    cout<<"1st number="<<a<<endl;
    cout<<"2nd number="<<b;
    return 0;
}
