#define _POSIX_C_SOURCE 200809L

#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>
#include <stdio.h>

enum { THREADS = 4, REPEATS = 50000 };

static atomic_int split_counter;
static atomic_int atomic_counter;
static int mutex_counter;
static pthread_mutex_t counter_mutex = PTHREAD_MUTEX_INITIALIZER;

static void *count(void *unused) {
    (void)unused;
    for (int i = 0; i < REPEATS; ++i) {
        int snapshot = atomic_load_explicit(&split_counter, memory_order_relaxed);
        if (i % 100 == 0) sched_yield();
        atomic_store_explicit(&split_counter, snapshot + 1, memory_order_relaxed);

        atomic_fetch_add_explicit(&atomic_counter, 1, memory_order_relaxed);

        pthread_mutex_lock(&counter_mutex);
        ++mutex_counter;
        pthread_mutex_unlock(&counter_mutex);
    }
    return NULL;
}

int main(void) {
    pthread_t workers[THREADS];
    for (int i = 0; i < THREADS; ++i) {
        if (pthread_create(&workers[i], NULL, count, NULL) != 0) {
            fputs("pthread_create failed\n", stderr);
            return 1;
        }
    }
    for (int i = 0; i < THREADS; ++i) {
        pthread_join(workers[i], NULL);
    }

    const int expected = THREADS * REPEATS;
    printf("expected=%d split-load-store=%d atomic-rmw=%d mutex=%d\n",
           expected, atomic_load(&split_counter), atomic_load(&atomic_counter), mutex_counter);
    puts("An atomic variable does not make a multi-step load/modify/store atomic.");
    return atomic_load(&atomic_counter) == expected && mutex_counter == expected ? 0 : 1;
}
