#define _POSIX_C_SOURCE 200809L

#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    sigset_t blocked, previous;
    sigemptyset(&blocked);
    sigaddset(&blocked, SIGUSR1);
    if (sigprocmask(SIG_BLOCK, &blocked, &previous) == -1) {
        perror("sigprocmask");
        return 1;
    }

    pid_t child = fork();
    if (child == -1) {
        perror("fork");
        return 1;
    }
    if (child == 0) {
        kill(getppid(), SIGUSR1);
        _exit(0);
    }

    int received = 0;
    int error = sigwait(&blocked, &received);
    if (error != 0) {
        fprintf(stderr, "sigwait failed: %d\n", error);
        return 1;
    }
    printf("parent synchronously received signal=%d from child action\n", received);
    waitpid(child, NULL, 0);
    sigprocmask(SIG_SETMASK, &previous, NULL);
    return received == SIGUSR1 ? 0 : 1;
}
