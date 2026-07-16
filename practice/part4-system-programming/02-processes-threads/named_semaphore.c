#define _POSIX_C_SOURCE 200809L

#include <fcntl.h>
#include <pthread.h>
#include <semaphore.h>
#include <stdatomic.h>
#include <stdio.h>
#include <time.h>
#include <unistd.h>

static sem_t *slots;
static atomic_int active;
static atomic_int maximum_active;

static void update_maximum(int candidate) {
    int current = atomic_load(&maximum_active);
    while (candidate > current && !atomic_compare_exchange_weak(&maximum_active, &current, candidate)) {
        /* current is refreshed by compare_exchange. */
    }
}

static void *use_slot(void *argument) {
    long id = (long)argument;
    if (sem_wait(slots) == -1) {
        perror("sem_wait");
        return (void *)1;
    }
    int now = atomic_fetch_add(&active, 1) + 1;
    update_maximum(now);
    printf("worker %ld entered, active=%d\n", id, now);

    const struct timespec pause = {0, 20 * 1000 * 1000};
    nanosleep(&pause, NULL);
    atomic_fetch_sub(&active, 1);
    sem_post(slots);
    return NULL;
}

int main(void) {
    char name[64];
    snprintf(name, sizeof(name), "/cs101-sem-%ld", (long)getpid());
    sem_unlink(name);
    slots = sem_open(name, O_CREAT | O_EXCL, 0600, 2);
    if (slots == SEM_FAILED) {
        perror("sem_open");
        return 1;
    }

    pthread_t workers[4];
    for (long i = 0; i < 4; ++i) {
        if (pthread_create(&workers[i], NULL, use_slot, (void *)i) != 0) {
            fputs("pthread_create failed\n", stderr);
            sem_close(slots);
            sem_unlink(name);
            return 1;
        }
    }
    for (int i = 0; i < 4; ++i) {
        pthread_join(workers[i], NULL);
    }

    printf("maximum concurrent workers=%d (limit=2)\n", atomic_load(&maximum_active));
    sem_close(slots);
    sem_unlink(name);
    return atomic_load(&maximum_active) <= 2 ? 0 : 1;
}
