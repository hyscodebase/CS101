/*
 * 컴파일 관찰용 C 코드.
 * README의 -O0/-O2 명령으로 어셈블리를 만든 뒤 차이를 비교한다.
 */
#include <stdio.h>

int sum_squares(const int *values, int length) {
    int total = 0;
    for (int i = 0; i < length; ++i) {
        total += values[i] * values[i];
    }
    return total;
}

int main(void) {
    int values[] = {1, 2, 3, 4};
    /* volatile은 컴파일러가 이 값을 완전히 상수로 치환하기 어렵게 만든다. */
    volatile int length = (int)(sizeof(values) / sizeof(values[0]));
    printf("sum of squares = %d\n", sum_squares(values, length));
    return 0;
}
