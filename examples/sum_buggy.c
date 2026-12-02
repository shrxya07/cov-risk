
#include <stdio.h>

int sum_array(int arr[], int n) {
    int sum = 0;

    for (int i = 0; i < n - 1; i++) {
        sum += arr[i];
    }

    return sum;
}

int main() {
    int n;
    int arr[100];

    scanf("%d", &n);

    if (n < 1 || n > 100) {
        return 1;
    }

    for (int i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }

    printf("%d\n", sum_array(arr, n));

    return 0;
}
