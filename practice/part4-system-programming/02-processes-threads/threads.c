#define _POSIX_C_SOURCE 200809L

#include <pthread.h>
#include <stdio.h>
#include <unistd.h>

struct Work {
    int index;
    int *shared_results;
};

static void *run(void *argument) {
    struct Work *work = argument;
    work->shared_results[work->index] = (work->index + 1) * 10;
    printf("thread %d: process=%ld result-address=%p\n",
           work->index,
           (long)getpid(),
           (void *)&work->shared_results[work->index]);
    return NULL;
}

int main(void) {
    enum { THREAD_COUNT = 3 };
    pthread_t threads[THREAD_COUNT];
    int results[THREAD_COUNT] = {0};
    struct Work work[THREAD_COUNT];

    for (int i = 0; i < THREAD_COUNT; ++i) {
        work[i] = (struct Work){i, results};
        int error = pthread_create(&threads[i], NULL, run, &work[i]);
        if (error != 0) {
            fprintf(stderr, "pthread_create failed: %d\n", error);
            return 1;
        }
    }
    for (int i = 0; i < THREAD_COUNT; ++i) {
        int error = pthread_join(threads[i], NULL);
        if (error != 0) {
            fprintf(stderr, "pthread_join failed: %d\n", error);
            return 1;
        }
    }
    printf("shared results: %d %d %d\n", results[0], results[1], results[2]);
    return results[2] == 30 ? 0 : 1;
}
