#include <iostream>
using namespace std;
int main (){
    int arr[50][50]={0};
    int n ,m ;
    cout << "Enter row " << endl;
    cin >> n;
    cout << "Enter comlumn " << endl;
    cin >> m;
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
        int x;
    cout<< "Enter element \t"<<i<<"x"<<j<<endl;
    cin>> x;
    arr[i][j]=x;
    }}
    for (int i=0;i<n;i++){
        for (int j=0;j<m;j++){
        cout << arr[i][j] << "\t " ;
    }
    cout << "\n";
}
cout << "\n";
        //inverse matrix
        for (int i=0;i<m;i++){
            for (int j=0;j<n;j++ ){
                cout << arr[j][i] << "\t";
            }
            cout << "\n";
        }

    
    return 0;

}