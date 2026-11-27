// #include <iostream>
// using namespace std;

// int linear_search(int arr[], int n, int target){
//     for(int i = 0; i < n; i++){
//         if (arr[i] == target){
//             return i;
//         }
//     }
//     return -1;
// }
// int factorial(int n){
//     if (n == 0){
//         return 1;
//     return n * factorial(n -1)
//     }
// }
// int main(){
//     int arr[] = {20, 30, 40, 50, 60, 70};
//     int n = 6;
//     int target = 40;
//     cout << linear_search(arr,n,target);

//     return 0;
// }
#include <iostream>
#include <algorithm>
using namespace std;

int main() {
    int arr[] = {40, 10, 50, 20, 30};
    int n = 5;
    sort(arr, arr + n);
    cout << "Ascending: ";
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }
    cout << endl;
    sort(arr, arr + n, greater<int>());
    cout << "Descending: ";
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }
    cout << endl;
    return 0;
}
