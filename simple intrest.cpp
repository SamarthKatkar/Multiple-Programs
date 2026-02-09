#include<iostream>
using namespace std;
int main()
{
    int p,n,r,si;
    cout<<"Enter principle amount:"<<endl;
    cin>>p;
    cout<<"Enter time period:"<<endl;
    cin>>n;
    cout<<"Enter roi:"<<endl;
    cin>>r;
    si=(p*n*r)/100;
    cout<<"Simple intrest is "<<si<<endl;
    cout<<"You have to pay total "<<si+p<<endl;
    return 0;

}
