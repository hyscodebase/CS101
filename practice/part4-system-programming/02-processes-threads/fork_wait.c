#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    printf("parent before fork: pid=%ld\n", (long)getpid());
    fflush(stdout);

    pid_t child = fork();
    if (child == -1) {
        perror("fork");
        return 1;
    }
    if (child == 0) {
        printf("child: pid=%ld ppid=%ld\n", (long)getpid(), (long)getppid());
        fflush(stdout);
        _exit(7);
    }

    int status = 0;
    pid_t collected = waitpid(child, &status, 0);
    if (collected == -1) {
        perror("waitpid");
        return 1;
    }
    printf("parent collected pid=%ld, exited=%s, status=%d\n",
           (long)collected,
           WIFEXITED(status) ? "yes" : "no",
           WIFEXITED(status) ? WEXITSTATUS(status) : -1);
    return WIFEXITED(status) && WEXITSTATUS(status) == 7 ? 0 : 1;
}
