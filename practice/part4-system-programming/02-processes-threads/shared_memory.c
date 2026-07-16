#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
#ifdef MAP_ANONYMOUS
    const int anonymous_flag = MAP_ANONYMOUS;
#else
    const int anonymous_flag = MAP_ANON;
#endif
    int *shared = mmap(NULL, sizeof(*shared), PROT_READ | PROT_WRITE,
                       MAP_SHARED | anonymous_flag, -1, 0);
    if (shared == MAP_FAILED) {
        perror("mmap");
        return 1;
    }
    *shared = 10;

    pid_t child = fork();
    if (child == -1) {
        perror("fork");
        munmap(shared, sizeof(*shared));
        return 1;
    }
    if (child == 0) {
        *shared += 5;
        _exit(0);
    }

    if (waitpid(child, NULL, 0) == -1) {
        perror("waitpid");
        munmap(shared, sizeof(*shared));
        return 1;
    }
    printf("parent sees shared value=%d\n", *shared);
    int correct = *shared == 15;
    munmap(shared, sizeof(*shared));
    return correct ? 0 : 1;
}
