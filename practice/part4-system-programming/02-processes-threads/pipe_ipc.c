#define _POSIX_C_SOURCE 200809L

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int channel[2];
    if (pipe(channel) == -1) {
        perror("pipe");
        return 1;
    }

    pid_t child = fork();
    if (child == -1) {
        perror("fork");
        return 1;
    }
    if (child == 0) {
        close(channel[1]);
        char buffer[64];
        ssize_t count = read(channel[0], buffer, sizeof(buffer));
        if (count < 0) _exit(1);
        for (ssize_t i = 0; i < count; ++i) {
            buffer[i] = (char)toupper((unsigned char)buffer[i]);
        }
        write(STDOUT_FILENO, "child received: ", 16);
        write(STDOUT_FILENO, buffer, (size_t)count);
        write(STDOUT_FILENO, "\n", 1);
        close(channel[0]);
        _exit(0);
    }

    close(channel[0]);
    const char message[] = "pipe message";
    if (write(channel[1], message, sizeof(message) - 1) != (ssize_t)(sizeof(message) - 1)) {
        perror("write pipe");
    }
    close(channel[1]); /* The reader can observe EOF only after all writers close. */

    int status = 0;
    waitpid(child, &status, 0);
    return WIFEXITED(status) && WEXITSTATUS(status) == 0 ? 0 : 1;
}
