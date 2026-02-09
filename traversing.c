#include<stdio.h>
int main()
{ while(1)
  {
    int i,n,a[30];
    printf("Enter array size:\n");
    scanf("%d",&n);
    printf("Enter %d elements:\n",n);
    for(i=0;i<n;i++)
    {
      scanf("%d",&a[i]);
    }
    printf("Array after traversing:\n");
    for(i=0;i<=n-1;i++)
    {
        printf("%d\t",a[i]);
    }
    printf("\n");
  }



}
