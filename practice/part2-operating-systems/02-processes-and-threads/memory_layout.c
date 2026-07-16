/* 코드, 초기화 데이터, BSS, 힙, 스택의 주소를 한 실행에서 비교한다. */
#include <stdio.h>
#include <stdlib.h>

int initialized_global = 7;
int uninitialized_global;

static void function_in_text(void) {}

int main(void) {
    int stack_value = 1;
    int *heap_value = malloc(sizeof *heap_value);
    if (heap_value == NULL) {
        perror("malloc");
        return 1;
    }
    *heap_value = 2;
    printf("text(function) : %p\n", (void *)(function_in_text));
    printf("data(global)   : %p value=%d\n", (void *)&initialized_global, initialized_global);
    printf("bss(global)    : %p value=%d\n", (void *)&uninitialized_global, uninitialized_global);
    printf("heap(malloc)   : %p value=%d\n", (void *)heap_value, *heap_value);
    printf("stack(local)   : %p value=%d\n", (void *)&stack_value, stack_value);
    free(heap_value);
    return 0;
}
